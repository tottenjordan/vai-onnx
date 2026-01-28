# Vertex AI Prediction testing

adapting [vertex-psc-benchmark](https://github.com/behardja/vertex-psc-benchmark/tree/main)

## setup
update `PROJECT_ID`

```bash
# authenticate
gcloud auth login
gcloud auth application-default login

# update this
export PROJECT_ID=<your-project-id>

# create .env file
touch .env

echo "PROJECT_ID=$PROJECT_ID" >> .env 
echo "LOCATION=us-central1" >> .env 
echo "BUCKET_URI=gs://$PROJECT_ID-pred-benchmark" >> .env 

source .env

# Create GCS Bucket
gsutil mb -l $LOCATION -p $PROJECT_ID $BUCKET_URI
```

### synchronize your virtual environment

```bash
uv sync
source .venv/bin/activate


# check python version (Python 3.11.14)
uv run python --version


# create notebook kernel
python -m ipykernel install --user --name=.venv --display-name "vai-onnx"
```

## Performance testing

In [`02_inference-benchmarking.ipynb`](02_inference-benchmarking.ipynb) notebook,
use [Locust](https://docs.locust.io/en/stable/what-is-locust.html) to run performance/load tests

<p align="center">
   <img src='imgs/locust_charts.png' width='800' height='545'>
</p>
