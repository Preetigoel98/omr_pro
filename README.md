# OMR Scanner Application

This project is a Django-based application for Optical Mark Recognition (OMR) that scans uploaded images of answer sheets and grades them automatically.

## Prerequisites

To run this application locally, you will need the following installed:

*   **Python 3.x**: Ensure you have Python installed. You can download it from [python.org](https://www.python.org/).
*   **pip**: Python package installer (usually comes with Python).

You will also need the following Python libraries:
*   `Django`
*   `opencv-python` (cv2)
*   `numpy` (typically required by opencv)

You can install these dependencies using the following command:

```bash
pip install django opencv-python numpy
```

## Setup and Commands to Run Locally

Since this directory appears to be a Django "app" (named `omr`) and a `templates` directory, you may need to integrate it into a complete Django project if one is not already present.

### If integrating into a new Django project:

1.  **Create a new Django project** (if you don't have `manage.py` in the root directory):
    ```bash
    django-admin startproject myproject .
    ```

2.  **Add the App to `INSTALLED_APPS`**:
    Open your `myproject/settings.py` file and add `'omr'` to the `INSTALLED_APPS` list.

    ```python
    INSTALLED_APPS = [
        ...
        'omr',
    ]
    ```

3.  **Configure Templates**:
    In `myproject/settings.py`, ensure the `DIRS` list in the `TEMPLATES` configuration points to the base directory where your `templates` folder is located:

    ```python
    import os
    # ...
    TEMPLATES = [
        {
            # ...
            'DIRS': [os.path.join(BASE_DIR, 'templates')],
            # ...
        },
    ]
    ```

4.  **Configure URLs**:
    In `myproject/urls.py`, route the URLs to the `omr` app's views (you will need to map `upload` and `process` views appropriately).

5.  **Create Media Directory**:
    The app saves uploaded files to a `media/` directory. Ensure you create it in the project root:
    ```bash
    mkdir media
    ```

6.  **Run Migrations**:
    ```bash
    python manage.py migrate
    ```

7.  **Run the Development Server**:
    Start the local server with the following command:
    ```bash
    python manage.py runserver
    ```

8.  **Access the Application**:
    Open your web browser and navigate to `http://127.0.0.1:8000/` (or the specific path you configured for the `upload` view) to use the OMR scanner.
