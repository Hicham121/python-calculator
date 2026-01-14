# Calculatrice Python - Exemple CI/CD

Une calculatrice simple avec pipeline CI/CD complet.

## Fonctionnalités
- Addition, soustraction, multiplication, division
- Tests unitaires complets
- Pipeline CI/CD avec GitHub Actions
- Containerisation avec Docker

## Installation

### Local
```bash
# Cloner le repository
git clone https://github.com/Hicham121/python-calculator.git
cd python-calculator

# Installer les dépendances
pip install -r requirements.txt

# Exécuter les tests
python -m pytest test_calculator.py -v

# Lancer l'application
python calculator.py