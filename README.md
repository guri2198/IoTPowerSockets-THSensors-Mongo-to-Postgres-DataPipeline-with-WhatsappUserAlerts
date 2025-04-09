# Energy Power Plugs and Temperature Sensors Data Migration pipeline with WhatsApp Nudges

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

## Problem statement
![Copy of Learning Journey Template-ILGC 3](https://github.com/user-attachments/assets/d1f89dcf-afaf-4fc0-bbc0-246a128d0f8b)

  
## Data Flow Architecture

![flow(1)](https://github.com/user-attachments/assets/919bf5b2-ce31-4c77-8ec7-d613216ac5a8)

## Realtime Architecture
![image](https://github.com/user-attachments/assets/e9f56895-418b-4385-86b4-acc74dbdc248)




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

### Instructions for Use
![Screenshot from 2024-10-29 11-44-30](https://github.com/user-attachments/assets/b6e2c2e2-5cd2-494a-868c-3a21db07d95f)

