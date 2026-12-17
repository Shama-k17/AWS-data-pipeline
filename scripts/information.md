Bronze Bucket Name: shama-data-pipeline-brozne-ap-south-1-dev 
Silver Bucket Name: shama-data-pipeline-silver-ap-south-1-dev 
Gold Bucket Name: shama-data-pipeline-gold-ap-south-1-dev

Script Bucket: shama-data-pipeline-script-ap-south-1-dev

Lambda function: yt-data-pipeline-json-to-parquet-dev

user: aws_cli_user (to access CLI)
      [get the access key and secret key]
    
Role: yt-data-pipeline-lambda-role-dev (lambda can access S3 and Glue)
      [attach policies]
      AWSLambdaBasicExecutionRole , s3_lambda_yt_pipeline_policy

      yt-data-pipeline-glue-role-dev (Glue can access S3)
      [Attach policies]
      AWSGlueServicesRole ,yt-data-pipeline-glue-access


SNS: arn:aws:sns:ap-south-1:516671521568:yt-data-pipeline-alerts-dev:35db284c-521a-4dc0-b051-a10bb70ecc57
yt-data-pipeline-alerts-dev


      
