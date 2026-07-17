import boto3

ec2 = boto3.client("ec2")

def lambda_handler(event, context):

    response = ec2.describe_instances()

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:

            instance_id = instance["InstanceId"]
            state = instance["State"]["Name"]

            print(f"Instance ID: {instance_id}")
            print(f"Current State: {state}")

            if state == "running":
                print(f"Stopping instance: {instance_id}")

                ec2.stop_instances(
                    InstanceIds=[instance_id]
                )

                print("Instance stopped successfully.")

            elif state == "stopped":
                print("Instance is already stopped.")

    return {
        "statusCode": 200,
        "body": "Automated Cost Optimizer Completed Successfully"
    }