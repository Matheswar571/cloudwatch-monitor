import boto3

# ── CONFIG ──────────────────────────────────────────────
REGION        = "ap-south-1"          # Mumbai – closest to Chennai
INSTANCE_ID   = "YOUR_EC2_INSTANCE_ID"  # Replace after launching EC2
SNS_EMAIL     = "your@email.com"         # Replace with your email
ALARM_PREFIX  = "SystemMetrics"
# ────────────────────────────────────────────────────────

cw  = boto3.client("cloudwatch",  region_name=REGION)
sns = boto3.client("sns",         region_name=REGION)

# 1. Create SNS topic for email alerts
print("Creating SNS topic...")
topic = sns.create_topic(Name="SystemMetricsAlerts")
topic_arn = topic["TopicArn"]

sns.subscribe(
    TopicArn=topic_arn,
    Protocol="email",
    Endpoint=SNS_EMAIL,
)
print(f"  ✔ SNS topic created. Check {SNS_EMAIL} and confirm the subscription.")

# 2. CPU Alarm — triggers when CPU > 80% for 2 minutes
print("Creating CPU alarm...")
cw.put_metric_alarm(
    AlarmName=f"{ALARM_PREFIX}-HighCPU",
    AlarmDescription="CPU usage exceeded 80%",
    MetricName="CPUUtilization",
    Namespace="AWS/EC2",
    Statistic="Average",
    Period=120,
    EvaluationPeriods=1,
    Threshold=80.0,
    ComparisonOperator="GreaterThanThreshold",
    Dimensions=[{"Name": "InstanceId", "Value": INSTANCE_ID}],
    AlarmActions=[topic_arn],
    OKActions=[topic_arn],
)
print("  ✔ CPU alarm created.")

# 3. Network In Alarm — triggers when NetworkIn > 50 MB
print("Creating Network alarm...")
cw.put_metric_alarm(
    AlarmName=f"{ALARM_PREFIX}-HighNetworkIn",
    AlarmDescription="High inbound network traffic detected",
    MetricName="NetworkIn",
    Namespace="AWS/EC2",
    Statistic="Sum",
    Period=300,
    EvaluationPeriods=1,
    Threshold=52428800,   # 50 MB in bytes
    ComparisonOperator="GreaterThanThreshold",
    Dimensions=[{"Name": "InstanceId", "Value": INSTANCE_ID}],
    AlarmActions=[topic_arn],
)
print("  ✔ Network alarm created.")

# 4. CloudWatch Dashboard
print("Creating CloudWatch dashboard...")
import json
dashboard_body = {
    "widgets": [
        {
            "type": "metric",
            "x": 0, "y": 0, "width": 12, "height": 6,
            "properties": {
                "title": "CPU Utilization",
                "metrics": [["AWS/EC2", "CPUUtilization",
                              "InstanceId", INSTANCE_ID]],
                "period": 60,
                "stat": "Average",
                "view": "timeSeries",
                "region": REGION,
            }
        },
        {
            "type": "metric",
            "x": 12, "y": 0, "width": 12, "height": 6,
            "properties": {
                "title": "Network In / Out",
                "metrics": [
                    ["AWS/EC2", "NetworkIn",  "InstanceId", INSTANCE_ID],
                    ["AWS/EC2", "NetworkOut", "InstanceId", INSTANCE_ID],
                ],
                "period": 60,
                "stat": "Sum",
                "view": "timeSeries",
                "region": REGION,
            }
        },
        {
            "type": "alarm",
            "x": 0, "y": 6, "width": 24, "height": 3,
            "properties": {
                "title": "Active Alarms",
                "alarms": [
                    f"arn:aws:cloudwatch:{REGION}:*:alarm:{ALARM_PREFIX}-HighCPU",
                    f"arn:aws:cloudwatch:{REGION}:*:alarm:{ALARM_PREFIX}-HighNetworkIn",
                ]
            }
        }
    ]
}

cw.put_dashboard(
    DashboardName="SystemMetricsDashboard",
    DashboardBody=json.dumps(dashboard_body),
)
print("  ✔ CloudWatch dashboard created.")
print("\n✅ All done! Open AWS Console → CloudWatch → Dashboards to view.")
