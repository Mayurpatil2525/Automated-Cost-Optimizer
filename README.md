# 🚀 Automated Cost Optimizer using AWS

## 📌 Project Overview

The **Automated Cost Optimizer** is an AWS cloud automation project that helps reduce unnecessary AWS costs by automatically detecting running EC2 instances and stopping them using AWS Lambda. The solution is triggered automatically on a schedule using Amazon EventBridge, and all execution details are recorded in Amazon CloudWatch Logs.

---

## 🎯 Purpose

The purpose of this project is to reduce unnecessary AWS billing by automatically stopping running EC2 instances when they are no longer required.

---

## ☁️ AWS Services Used

* Amazon EC2
* AWS Lambda
* Amazon EventBridge
* Amazon CloudWatch
* AWS IAM
* Python (Boto3 SDK)

---

## ⚙️ Project Workflow

1. EventBridge triggers the Lambda function automatically.
2. Lambda checks all EC2 instances.
3. If an instance is in the **Running** state, Lambda stops it.
4. CloudWatch stores execution logs.
5. This helps reduce unnecessary EC2 running costs.

---

## 📂 Project Structure

```text
Automated-Cost-Optimizer/
│
├── lambda_function.py
├── README.md
├── requirements.txt
├── .gitignore
└── screenshots/
```

---

## ▶️ How to Run

1. Create an EC2 instance.
2. Create an IAM Role with EC2 and CloudWatch permissions.
3. Create an AWS Lambda function.
4. Upload the Python code.
5. Attach the IAM Role.
6. Create an EventBridge trigger.
7. Test the Lambda function.
8. Verify logs in CloudWatch.
9. Verify that the EC2 instance is automatically stopped.

---

## 📸 Screenshots

Screenshots are available inside the **screenshots/** folder.

* EC2 Instance
* Lambda Function
* Lambda Test
* EventBridge Trigger
* IAM Role
* CloudWatch Logs

---

## ✅ Output

* Successfully detected running EC2 instances.
* Automatically stopped running EC2 instances.
* Generated execution logs in CloudWatch.
* Reduced unnecessary AWS compute costs.

---

## 🚀 Future Enhancements

* Stop only tagged EC2 instances.
* Send email notifications using Amazon SNS.
* Monitor CPU utilization before stopping instances.
* Generate automated cost reports.

---

## 👨‍💻 Author

**Mayur Pankaj Patil**

B.Tech (Artificial Intelligence & Machine Learning)

R. C. Patel Institute of Technology

AWS Capstone Project
