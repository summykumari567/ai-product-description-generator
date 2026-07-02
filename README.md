# 🛍️ AI Product Description Generator

AI Product Description Generator is a web application built with **Python**, **Streamlit**, and the **OpenAI API** that creates high-quality, engaging, and SEO-friendly product descriptions in seconds. Simply enter a product name, category, features, and preferred writing tone to generate professional product descriptions suitable for e-commerce websites and online marketplaces.

---

## 🚀 Features

* Generate AI-powered product descriptions
* SEO-friendly content generation
* Multiple writing tones (Professional, Marketing, Friendly, Luxury, Minimal)
* Highlights product benefits and key features
* Simple and responsive Streamlit interface
* Fast and easy to use

---

## 📂 Project Structure

```text
ai-product-description-generator/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── src/
│   ├── generator.py
│   └── prompts.py
│
└── screenshots/
    └── demo.png
```

---

## 🛠️ Tech Stack

* Python 3.9+
* Streamlit
* OpenAI API
* python-dotenv

---

## 📋 Prerequisites

Before running the application, ensure you have:

* Python 3.9 or later
* An OpenAI API Key
* Git (optional)

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/summykumari567/ai-product-description-generator.git

cd ai-product-description-generator
```

### 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure the API Key

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open your browser and visit:

```text
http://localhost:8501
```

---

## 💻 How to Use

1. Enter the **Product Name**.
2. Enter the **Product Category**.
3. Add the **Product Features**.
4. Select the desired **Writing Tone**.
5. Click **Generate Description**.
6. Copy the AI-generated product description for your website or marketplace listing.

---

## 📌 Example Input

**Product Name**

```text
Wireless Bluetooth Earbuds
```

**Category**

```text
Electronics
```

**Features**

```text
Bluetooth 5.3
Active Noise Cancellation
40 Hours Battery Backup
Fast Charging
IPX5 Water Resistant
Touch Controls
```

**Writing Tone**

```text
Marketing
```

---

## 📌 Example Output

```text
Experience premium sound quality with the Wireless Bluetooth Earbuds, designed for music lovers and professionals alike. Equipped with Bluetooth 5.3 technology, these earbuds deliver a fast, stable, and seamless wireless connection. Enjoy immersive audio with Active Noise Cancellation while the 40-hour battery backup keeps you powered throughout the day. The fast-charging feature ensures less waiting and more listening, while the IPX5 water-resistant design makes them ideal for workouts and outdoor activities. Lightweight, comfortable, and easy to control with intuitive touch controls, these earbuds are the perfect companion for work, travel, and entertainment.
```

---

## 📸 Screenshot

Place your application screenshot inside the **screenshots** folder.

```text
screenshots/demo.png
```

Display it in the README using:

```markdown
![Application Screenshot](screenshots/demo.png)
```

---

## 🔮 Future Enhancements

* Generate multiple product descriptions
* One-click Copy to Clipboard
* Export descriptions as PDF
* Export descriptions as Word document
* Generate SEO Meta Title and Meta Description
* Multi-language support
* AI Product Title Generator
* AI Product Feature Generator

---

## 🤝 Contributing

Contributions are welcome!

1. Fork this repository.
2. Create a new feature branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Add new feature"
```

4. Push your branch.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

## 👩‍💻 Author

**Summy Kumari**

GitHub: https://github.com/summykumari567

---

## 📄 License

This project is licensed under the **MIT License**.

You are free to use, modify, and distribute this project for personal and commercial purposes.

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub. Your support helps motivate future improvements and new AI projects.
