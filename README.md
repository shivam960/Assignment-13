# 

# 

# \## 📘 Overview

# This project demonstrates how to automate Facebook Page posts using the \*\*official Facebook Graph API\*\*.  

# It supports three types of posts:

# 1\. \*\*Text Post\*\*

# 2\. \*\*Link Post\*\*

# 3\. \*\*Photo Post (via URL)\*\*

# 

# Built using \*\*Python\*\* and the \*\*`requests`\*\* library, it securely connects to the Facebook API without relying on any unauthorized scraping or Selenium automation.

# 

# ---

# 

# \## 🧠 Features

# \- Post \*\*text\*\*, \*\*links\*\*, or \*\*images\*\* directly to your Facebook Page.

# \- Uses \*\*environment variables\*\* to securely store tokens.

# \- Simple CLI-based interaction for quick testing.

# \- Fully compliant with Facebook’s Platform Policy.

# 

# ---

# 

# \## ⚙️ Requirements

# Install dependencies:

# ```bash

# pip install -r requirements.txt

# See chat for instructions



















\# 🔑 Setup Instructions



\## 1. Create a Meta Developer App



\* Go to \[Meta for Developers](https://developers.facebook.com/)

\* Create an app and connect it to your Facebook Page

\* Generate a long-lived Page Access Token (you'll need this to authenticate)



\## 2. Get Your Page ID



\* Visit \[Graph API Explorer](https://developers.facebook.com/tools/explorer/)

\* Run:



```

GET me/accounts

```



\* Copy the `id` of your desired Page



\## 3. Set Environment Variables



```bash

export PAGE\_ID="your\_page\_id\_here"

export PAGE\_ACCESS\_TOKEN="your\_page\_access\_token\_here"

```



\## 4. Run the Script



```bash

python app.py

```



\## 5. Choose a Post Type



```

1\) Text post

2\) Link post

3\) Photo post by URL

```

