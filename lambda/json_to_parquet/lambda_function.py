
import boto3
import awswrangler as wr
import pandas as pd
import json
import os
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# S3 bucket names
SOURCE_BUCKET = "shama-data-pipeline-brozne-ap-south-1-dev"
TARGET_BUCKET = "shama-data-pipeline-silver-ap-south-1-dev"

# Source folders
SOURCE_PREFIXES = [
    "youtube/raw_statistics/",
    "youtube/raw_statistics_reference_data/"
]

s3 = boto3.client("s3")


def convert_csv_to_parquet(source_key, target_key):

    source_path = f"s3://{SOURCE_BUCKET}/{source_key}"
    target_path = f"s3://{TARGET_BUCKET}/{target_key}"

    logger.info(f"Reading CSV: {source_path}")

    # Read CSV from Bronze
    df = wr.s3.read_csv(path=source_path)

    # Convert and write Parquet to Silver
    wr.s3.to_parquet(
        df=df,
        path=target_path,
        index=False,
        dataset=False
    )

    logger.info(f"Converted CSV to Parquet: {target_path}")


def convert_json_to_parquet(source_key, target_key):

    source_path = f"s3://{SOURCE_BUCKET}/{source_key}"
    target_path = f"s3://{TARGET_BUCKET}/{target_key}"

    logger.info(f"Reading JSON: {source_path}")

    # Download JSON from S3
    response = s3.get_object(
        Bucket=SOURCE_BUCKET,
        Key=source_key
    )

    data = json.loads(response["Body"].read())

    # YouTube category JSON contains an items array
    if isinstance(data, dict) and "items" in data:
        records = data["items"]
    elif isinstance(data, list):
        records = data
    else:
        records = [data]

    # Flatten nested JSON fields
    df = pd.json_normalize(records)

    if df.empty:
        logger.warning(f"No records found: {source_key}")
        return

    # Write Parquet to Silver
    wr.s3.to_parquet(
        df=df,
        path=target_path,
        index=False,
        dataset=False
    )

    logger.info(f"Converted JSON to Parquet: {target_path}")


def lambda_handler(event, context):

    total_processed = 0

    for prefix in SOURCE_PREFIXES:

        logger.info(f"Scanning Bronze prefix: {prefix}")

        paginator = s3.get_paginator("list_objects_v2")

        pages = paginator.paginate(
            Bucket=SOURCE_BUCKET,
            Prefix=prefix
        )

        for page in pages:

            for obj in page.get("Contents", []):

                source_key = obj["Key"]
                filename = source_key.split("/")[-1]

                if not filename:
                    continue

                # Change extension to parquet
                name_without_ext = os.path.splitext(filename)[0]
                target_key = (
                    source_key.replace(
                        SOURCE_BUCKET,
                        TARGET_BUCKET
                    )
                )

                target_key = (
                    target_key.rsplit("/", 1)[0]
                    + "/"
                    + name_without_ext
                    + ".parquet"
                )

                if filename.lower().endswith(".csv"):

                    convert_csv_to_parquet(
                        source_key,
                        target_key
                    )

                elif filename.lower().endswith(".json"):

                    convert_json_to_parquet(
                        source_key,
                        target_key
                    )

                else:
                    logger.info(f"Skipping unsupported file: {source_key}")
                    continue

                total_processed += 1

    logger.info(
        f"ETL completed. Total files processed: {total_processed}"
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Bronze to Silver ETL completed successfully",
            "total_files_processed": total_processed
        })
    }

