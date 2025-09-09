#!/usr/bin/env python3
import argparse, boto3

def main():
    ap = argparse.ArgumentParser(description="List unhealthy ALB targets")
    ap.add_argument("--profile", default=None, help="AWS profile name")
    args = ap.parse_args()

    session = boto3.Session(profile_name=args.profile) if args.profile else boto3.Session()
    elbv2 = session.client("elbv2")

    for tg in elbv2.describe_target_groups()["TargetGroups"]:
        arn = tg["TargetGroupArn"]
        name = tg.get("TargetGroupName", arn.split("/")[-1])
        health = elbv2.describe_target_health(TargetGroupArn=arn)["TargetHealthDescriptions"]
        bad = [h["Target"]["Id"] for h in health if h["TargetHealth"]["State"] != "healthy"]
        if bad:
            print(f"{name}: unhealthy -> {', '.join(bad)}")

if __name__ == "__main__":
    main()
