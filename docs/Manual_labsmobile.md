



# Labsmobile
  
Module for sending SMS via LabsMobile  

*Read this in other languages: [English](Manual_labsmobile.md), [Português](Manual_labsmobile.pr.md), [Español](Manual_labsmobile.es.md)*
  
![banner](imgs/banner-labsmobile.png)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  


## Description of the commands

### Send SMS
  
To send an SMS you must create an account at https://www.labsmobile.com/
|Parameters|Description|example|
| --- | --- | --- |
|Username||user@test.com|
|Password||*******|
|Destiny number||56999999999|
|Message||This is a test message|
|Optional wait time (seconds)|Maximum wait time for a response from labsmobile, in seconds. Default 60 seconds.|60|
|Assign result to variable||Variable|
