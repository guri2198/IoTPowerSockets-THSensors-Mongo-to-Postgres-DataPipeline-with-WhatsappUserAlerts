# Creating a README.md file with the provided content for the user to copy and paste easily.

readme_content = """
# Energy Power Plugs and Temperature Sensors Data Migration

## Overview

This repository contains a solution for migrating data from MongoDB documents, specifically targeting energy power plugs and temperature sensors data, using **Apache NiFi**. The goal is to streamline data extraction, transformation, and loading processes for efficient data management and analysis. Additionally, we will send WhatsApp nudges based on the processed data.

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running Apache NiFi](#running-apache-nifi)
- [Usage](#usage)
- [Sending WhatsApp Nudges](#sending-whatsapp-nudges)
- [Data Flow Diagram](#data-flow-diagram)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Seamless Data Migration:** Efficiently migrate data from MongoDB to a designated target storage.
- **Data Transformation:** Transform data to meet the target schema requirements.
- **Real-time Processing:** Leverage Apache NiFi’s real-time data processing capabilities.
- **Scalability:** Designed to handle large volumes of data with ease.
- **Error Handling:** Built-in error handling and logging for troubleshooting.
- **WhatsApp Notifications:** Send notifications based on data conditions.

## Prerequisites

Before you begin, ensure you have the following installed:

- [Apache NiFi](https://nifi.apache.org/download.html)
- [MongoDB](https://www.mongodb.com/try/download/community)
- Java (JDK 1.8 or later)
- A MongoDB instance with the energy power plugs and temperature sensors data
- A WhatsApp Business API account for sending nudges

## Installation

### Download and Install Apache NiFi

1. **Download Apache NiFi:**

   Visit the [Apache NiFi download page](https://nifi.apache.org/download.html) and download the latest binary release (e.g., `nifi-<version>-bin.tar.gz`).

2. **Extract the downloaded file:**

   ```bash
   tar -xzf nifi-<version>-bin.tar.gz
   cd nifi-<version>
