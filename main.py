import yaml
import logging
from job_config import JobConfig
from job_processor import JobProcessor
import os

def load_jobs(file_path):
    try:
        with open(file_path, "r") as stream:
            return yaml.safe_load(stream)
    except yaml.YAMLError as e:
        logging.error(e)
        raise

def find_job(jobs, criteria):
    for job in jobs:
        if all(job.get(key) == value for key, value in criteria.items()):
            return job
    return None

if __name__ == "__main__":
    jobs = load_jobs("jobs.yaml")
    task_name = os.environ.get('task_name',False)
    job_name_list = [_.get('name') for _ in jobs.get('jobs',[])]
    if task_name:
        message = 'Running individual task based on input'
        print(message)
        task_list = task_name.split(',')
        if len(task_list):
            message = '{0} task(s) have been detected, executing them in sequence'.format(len(task_list))
            print(message)
            for j in task_list:
                if j in job_name_list:
                    message = f'Job {j} is defined properly, will start to execute the task'
                    print(message)
                    criteria = {'name':j}
                    j = find_job(jobs["jobs"],criteria)
                    job_config = JobConfig(**j)
                    jb_processor = JobProcessor(job_config)
                    jb_processor.process_job()
                else:
                    message = f'Job {j} is not defined in the task definition, will skip this job'
                    print(message)
    else:
        message = 'No individual task input is passed, will execute all the queries'
        print(message)
        for j in jobs["jobs"]:
            message = f'Job {j} is defined properly, will start to execute the task'
            print(message)
            job_config = JobConfig(**j)
            jb_processor = JobProcessor(job_config)
            jb_processor.process_job()
