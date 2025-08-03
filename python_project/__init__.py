from sagemaker import image_uris

image_uri = image_uris.retrieve(
    framework='sklearn',
    region='eu-central-1',
    version='1.0-1',
    image_scope='inference'
)

print(image_uri)
