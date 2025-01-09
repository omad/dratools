# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "boto3",
# ]
# ///
import boto3

client = boto3.client('bedrock')

response = client.list_foundation_models(
    byInferenceType="ON_DEMAND"
)

models = response['modelSummaries']

print(f'I found {len(models)} available models.')

for model in models:
    print(f'- {model['modelId']}')

