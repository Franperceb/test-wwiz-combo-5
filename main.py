from fastapi import FastAPI
import uvicorn

# OpenTelemetry Imports
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
)
from opentelemetry.sdk.resources import Resource

# 1. Set up OpenTelemetry Initialization
# Set a resource to identify our service
resource = Resource(attributes={
    "service.name": "fastapi-observability-service"
})

# Create a TracerProvider
provider = TracerProvider(resource=resource)

# Use a ConsoleSpanExporter to print traces to the console
processor = SimpleSpanProcessor(ConsoleSpanExporter())
provider.add_span_processor(processor)

# Set the global TracerProvider
trace.set_tracer_provider(provider)

# Create the FastAPI app instance
app = FastAPI()

# 2. Apply the FastAPI instrumentation to the app
FastAPIInstrumentor.instrument_app(app)

# Define a simple root endpoint
@app.get("/")
def read_root():
    """A simple endpoint to demonstrate tracing."""
    return {"Hello": "World"}

# Run the application with uvicorn
if __name__ == "__main__":
    # This block allows running the app directly with `python your_file_name.py`
    # Uvicorn is a lightning-fast ASGI server.
    uvicorn.run(app, host="0.0.0.0", port=8000)