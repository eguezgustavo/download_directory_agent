# Basic Agent Project

## Overview
This project is a basic agent which uses Langchain. The main purpose is to retrieve the current day.

## Getting Started
To get started with this project, you will first need to clone it from its repository on GitHub:
```bash
git clone https://github.com/eguezgustavo/basic_agent.git
cd basic-agent
```
Then, install the necessary dependencies using Poetry:
```bash
poetry install
```
Afterwards, you can run the project by executing this command in your terminal:
```bash
python main.py
```
This will start the agent. It currently supports one simple query: “What day is today?” which returns the current day of the week.

## Dependencies
Ollama needs to run the `gpt-oss` in the host machine, not inside docker

## Usage
To use the agent, simply run `python main.py` in your terminal and provide it with queries related to emails. As of now, only one query has been implemented: “What day is today?” which returns the current day of the week. 
