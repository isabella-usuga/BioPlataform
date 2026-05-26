"""HTTP client for communicating with the BioPlatform backend API."""
import os
import requests
import streamlit as st

API = os.getenv('API_BASE_URL', 'http://localhost:8000/api')


def req(method, ep, data=None, files=None):
    """Make an authenticated HTTP request to the API."""
    headers = {}
    if st.session_state.get('token'):
        headers['Authorization'] = f"Bearer {st.session_state['token']}"
    try:
        response = requests.request(
            method, f"{API}/{ep}",
            json=data, files=files, headers=headers,
            timeout=30,
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:  # pylint: disable=broad-except
        st.error(f"Error API: {e}")
        return None


def get(ep):
    """Send a GET request to the given endpoint."""
    return req('GET', ep)


def post(ep, data=None, files=None):
    """Send a POST request to the given endpoint."""
    return req('POST', ep, data, files)


def patch(ep, data):
    """Send a PATCH request to the given endpoint."""
    return req('PATCH', ep, data)
