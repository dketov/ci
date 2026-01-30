#!/usr/bin/env python3
import sys
import os
import requests

JENKINS_URL = os.environ.get("JENKINS_URL")
JENKINS_TOKEN = os.environ.get("JENKINS_TOKEN")
try:
  JOB_PATH = sys.argv[1]
except:
  sys.exit(-1)

if not JOB_PATH or not JENKINS_URL or not JENKINS_TOKEN:
  sys.exit(-1)

url = f"{JENKINS_URL}/{JOB_PATH}/buildWithParameters"
creds = tuple(JENKINS_TOKEN.split(":"))
params = { 
  var: os.environ[var] 
  for var in os.environ
  if var.startswith("GITHUB_")
}

resp = requests.post(url, data=params, auth=creds)
location = resp.headers["Location"]

if not location:
  sys.exit(-1)

class JSON(dict):
  def __getattr__(self, name):
    obj = self[name]
    if isinstance(obj, dict):
      return JSON(obj)
    return obj

queue = JSON(requests.get(f"{location}/api/json", auth=creds).json())
print(f"jobid={queue.url}")
