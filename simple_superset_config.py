import os

# Basic security configuration
SECRET_KEY = os.environ.get('SECRET_KEY', 'KyXZ5kb36yhtaGdCtY1QoQ6yg1TzKR2O_cIRnWgG3p4')

# JWT Configuration for guest tokens
GUEST_TOKEN_JWT_SECRET = os.environ.get('GUEST_TOKEN_JWT_SECRET', 'KyXZ5kb36yhtaGdCtY1QoQ6yg1TzKR2O_cIRnWgG3p4')
GLOBAL_ASYNC_QUERIES_JWT_SECRET = os.environ.get('GLOBAL_ASYNC_QUERIES_JWT_SECRET', 'KyXZ5kb36yhtaGdCtY1QoQ6yg1TzKR2O_cIRnWgG3p4')

# Enable embedding features
FEATURE_FLAGS = {
    "EMBEDDED_SUPERSET": True,
    "EMBEDDABLE_CHARTS": True,
}

# Allow embedding in iframes
TALISMAN_ENABLED = False
WTF_CSRF_ENABLED = False

# Public role permissions for embedding
PUBLIC_ROLE_LIKE = "Gamma"