# Lab: Car Routes Lab

---

## Overview

This Flask app serves a small car catalog experience for Flatiron Cars. It exposes a home page and a model-specific route so users can check whether a vehicle is part of the fleet.

![Flatiron Cars route demo](docs/car-routes-demo.svg)

---

## Routes

- `GET /` returns `Welcome to Flatiron Cars`
- `GET /<model>` returns a message based on whether the requested model exists in the catalog

## Example Responses

- `/Crossroads` → `Flatiron Crossroads is in our fleet!`
- `/realCar` → `No models called realCar exists in our catalog`

## Development Notes

- The app uses Flask and a small in-memory list of existing models.
- Comments explain the purpose of each route and how the catalog lookup works.
- The README has been updated to describe the current behavior of the application.

## Tools and Resources

- Flask Quickstart: https://flask.palletsprojects.com/en/stable/quickstart/
- Make a README: https://makeareadme.com/
