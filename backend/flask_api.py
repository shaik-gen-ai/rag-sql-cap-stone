from flask import Flask, request, jsonify
from query_guard_rails import (
            is_healthcare_query
        )
from flask_jwt_extended import (
    JWTManager,
    jwt_required,
    get_jwt_identity
)

from backend.auth_api import auth_blueprint
from agents.reactive_agent import invoke_agent
from backend.config import JWT_SECRET_KEY
from backend.logger import logger
from sql.sql_service import (
    log_chat_audit
)

import time

# ---------------------------------------------------
# Flask App Initialization
# ---------------------------------------------------

app = Flask(__name__)

# ---------------------------------------------------
# JWT Configuration
# ---------------------------------------------------

app.config["JWT_SECRET_KEY"] = JWT_SECRET_KEY

jwt = JWTManager(app)

# ---------------------------------------------------
# Register Authentication Blueprint
# ---------------------------------------------------

app.register_blueprint(auth_blueprint)

# ---------------------------------------------------
# Health Check API
# ---------------------------------------------------

@app.route("/health", methods=["GET"])
def health_check():

    return jsonify(
        {
            "status": "UP",
            "message": "Healthcare AI Backend Running"
        }
    )

# ---------------------------------------------------
# Protected Chat API
# ---------------------------------------------------

@app.route("/chat", methods=["POST"])
@jwt_required()
def chat():

    start_time = time.time()

    try:

        # ---------------------------------------------
        # Authenticated User
        # ---------------------------------------------

        current_user = get_jwt_identity()

        # ---------------------------------------------
        # Request Payload
        # ---------------------------------------------

        data = request.json

        if not data:

            return jsonify(
                {
                    "error": "Invalid JSON request"
                }
            ), 400

        user_query = data.get("query")

        if not user_query:

            return jsonify(
                {
                    "error": "Query field missing"
                }
            ), 400

        # ---------------------------------------------
        # Logging Request
        # ---------------------------------------------

        logger.info(
            f"User Query Received | "
            f"User={current_user} | "
            f"Query={user_query}"
        )

        # ---------------------------------------------
        # Agent Invocation
        # ---------------------------------------------
        if not is_healthcare_query(user_query):
            return jsonify(
                {
                    "query": user_query,
                    "response":
                        "I don't know the answer to that."
                }
            )
        response = invoke_agent(user_query)

        # ---------------------------------------------
        # Latency Calculation
        # ---------------------------------------------

        latency = round(
            time.time() - start_time,
            2
        )

        # ---------------------------------------------
        # Logging Response
        # ---------------------------------------------

        logger.info(
            f"Agent Response Generated | "
            f"User={current_user} | "
            f"Latency={latency}s"
        )
        
        # ---------------------------------------------
        # Audit Logging
        # ---------------------------------------------
        
        log_chat_audit(
            
            user_email=current_user,
            
            query=user_query,
            
            tool_used="reactive_agent",
            
            datasource="hybrid",
            
            latency=latency,
            
            intent="chat_query",
            
            response=response
        )
        # ---------------------------------------------
        # Final API Response
        # ---------------------------------------------

        return jsonify(
            {
                "user": current_user,
                "query": user_query,
                "response": response,
                "latency_seconds": latency
            }
        )
    
    

    # -------------------------------------------------
    # Exception Handling
    # -------------------------------------------------

    except Exception as e:

        logger.exception(
            f"Flask API Error: {str(e)}"
        )

        return jsonify(
            {
                "error": str(e)
            }
        ), 500

# ---------------------------------------------------
# Main Runner
# ---------------------------------------------------

if __name__ == "__main__":

    logger.info(
        "Starting Healthcare AI Flask Backend..."
    )

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )