# How to Use Miso Soup

---

## 1. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/EpsilonA-Star/miso-soup.git
cd miso-soup
```

---

## 2. Install Dependencies

- **Python**:

  ```bash
  python -m venv venv
  source venv/bin/activate   # On Windows: venv\Scripts\activate
  pip install -r requirements.txt
  ```

- **Node.js**:

  ```bash
  npm install
  ```

---

## 3. Obtain an OpenRouter API Key

1. Go to [OpenRouter](https://openrouter.ai/) and sign up or log in.
2. Navigate to your **Account Settings** → **API Keys**.
3. Click **Create New Key**, give it a name (e.g., "miso-soup"), and copy the generated key.
   - **Important:** Store this key securely; it will not be shown again.

---

## 4. Configure the API Key

Create a configuration file (e.g., `.env` or `config.yaml`) in the project root and add your key:

```bash
# Example .env file
OPENROUTER_API_KEY=your_api_key_here
```

Alternatively, set the environment variable directly in your shell:

```bash
export OPENROUTER_API_KEY="your_api_key_here"
```

*Check the project's documentation for the exact configuration method (environment variable, config file, command‑line flag, etc.).*

---

## 5. Verify It Works

uv run main.py "(Your input here)"

---

## Troubleshooting

- **API key errors**: Double‑check that the key is correctly set in the environment/config and has the necessary permissions on OpenRouter.
- **Missing dependencies**: Re‑run the installation step for your language.
- **Permission issues**: Ensure you have execute permissions on scripts/binaries (`chmod +x script.sh`).

---

## Additional Resources

- **OpenRouter Documentation**: https://openrouter.ai/docs
- **Project Repository**: https://github.com/EpsilonA-Star/miso-soup
- **Issues & Support**: Open an issue on GitHub if you encounter problems.

---

*Happy cooking with Miso Soup!*
