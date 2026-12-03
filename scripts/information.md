Bronze Bucket Name: shama-data-pipeline-brozne-ap-south-1-dev 
Silver Bucket Name: shama-data-pipeline-silver-ap-south-1-dev 
Gold Bucket Name: shama-data-pipeline-gold-ap-south-1-dev

Script Bucket: shama-data-pipeline-script-ap-south-1-dev

Lambda function: yt-data-pipeline-json-to-parquet-dev

user: aws_cli_user (to access CLI)
      [get the access key and secret key]
    
Role: yt-data-pipeline-lambda-role-dev
      [attach policies to access S3]
      AWSLambdaBasicExecutionRole , s3_lambda_yt_pipeline_policy

      
