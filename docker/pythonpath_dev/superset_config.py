import os

# Only JWT configuration for guest tokens
GUEST_TOKEN_JWT_SECRET = os.environ.get('GUEST_TOKEN_JWT_SECRET', 'KyXZ5kb36yhtaGdCtY1QoQ6yg1TzKR2O_cIRnWgG3p4')
GLOBAL_ASYNC_QUERIES_JWT_SECRET = os.environ.get('GLOBAL_ASYNC_QUERIES_JWT_SECRET', 'KyXZ5kb36yhtaGdCtY1QoQ6yg1TzKR2O_cIRnWgG3p4')

# Enable embedding
FEATURE_FLAGS = {
    "EMBEDDED_SUPERSET": True,
}

# CORS for your React app
ENABLE_CORS = True
CORS_OPTIONS = {
    'supports_credentials': True,
    'allow_headers': ['Content-Type', 'Authorization', 'X-CSRFToken'],
    'resources': {
        '/api/*': {'origins': ['http://localhost:3000', 'http://localhost:3001']},
        '/superset/*': {'origins': ['http://localhost:3000', 'http://localhost:3001']},
    }
}