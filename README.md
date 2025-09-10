# Physics Microservice (Python API Integration)

This project demonstrates the design and implementation of a lightweight, standalone microservice for performing physics-based calculations. It is built using Python, FastAPI, and Uvicorn, showcasing a modern approach to creating scalable and interoperable engineering tools.

The primary goal is to demonstrate an understanding of service-oriented architecture, where complex logic is encapsulated into reusable, network-accessible services.

## Technologies Used
* **Python:** The core programming language for the service.
* **FastAPI:** A modern, high-performance web framework for building APIs.
* **Uvicorn:** A lightning-fast ASGI server, used to run the FastAPI application.
* **Pydantic:** Used by FastAPI for data validation and defining clear data schemas.

## Running the Microservice

1.  **Set up the environment:**
    ```bash
    # Create and activate a virtual environment
    python -m venv venv
    .\venv\Scripts\activate
    
    # Install dependencies
    pip install -r requirements.txt
    ```

2.  **Launch the server:**
    From the project's root directory, run the following command to start the Uvicorn server:
    ```bash
    uvicorn app.main:app --reload
    ```
    The API will be live and listening at `http://127.0.0.1:8000`.

## Interactive API Documentation

A key feature of FastAPI is its ability to **automatically generate interactive documentation** from the Python source code. This ensures the documentation is always accurate and up-to-date.

Once the server is running, navigate to `http://127.0.0.1:8000/docs` in your web browser to access a live, interactive UI for testing the API endpoints.

### Working Example

Below is a screenshot showing a successful test of the `/calculate/safety-factor` endpoint using the interactive `/docs` UI.

<img width="891" height="1042" alt="image" src="https://github.com/user-attachments/assets/1d2b23e6-3753-4168-adab-296fb0c758e3" />

## Integration in an Engineering Ecosystem

This project is a perfect example of a component designed for integration. As an independent service, it is built to connect with and enhance other tools in a CAE workflow.

### How it Relates to the Senior CAE Integration Role

* **Interoperability:** This API acts as a universal translator, allowing diverse systems (written in different languages) to share logic and data.
* **System-Level Design:** It demonstrates the ability to design decoupled, modular systems, which are more scalable and maintainable than monolithic applications.
* **Vertically Integrated Solutions:** This service is a key component in a vertically integrated stack, providing a specialized "calculation engine" that can be plugged into visualization platforms, dashboards, or other tools.

### Integration with C++ Applications

While this service is written in Python for rapid development, its core logic could be a high-performance C++ library. A common and powerful pattern is to wrap a compiled C++ calculation engine with a lightweight Python API like this one. This provides the "best of both worlds": the raw computational speed of C++ for the core task and the ease of integration and networking of Python for the web-facing layer.

### Integration with NVIDIA Omniverse

This microservice is designed to integrate seamlessly with NVIDIA Omniverse. An Omniverse Kit-based extension would act as a client to this service in a workflow like this:

1.  A user selects a 3D model (a USD Prim) inside an Omniverse application.
2.  An extension reads CAE-related properties (e.g., `simulated_stress`, `yield_strength`) from the Prim's attributes.
3.  The extension sends these properties in an HTTP request to this microservice's `/calculate/safety-factor` endpoint.
4.  The microservice performs the calculation and returns the `safety_factor` in a JSON response.
5.  The Omniverse extension receives the response and writes the calculated `safety_factor` back as a new attribute on the USD Prim, making the calculated data a persistent part of the digital twin, visible to all live collaborators.
