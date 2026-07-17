from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    create_access_token
)

from sql.auth_queries import get_user_by_email
from backend.auth_utils import verify_password


auth_blueprint = Blueprint(
    'auth',
    __name__
)


@auth_blueprint.route('/login', methods=['POST'])
def login():

    try:

        data = request.json

        email = data.get('email')
        password = data.get('password')

        if not email or not password:

            return jsonify(
                {
                    'error': 'Email and Password required'
                }
            ), 400

        user = get_user_by_email(email)

        if not user:

            return jsonify(
                {
                    'error': 'Invalid user'
                }
            ), 401

        stored_password = user.password

        if not verify_password(
            password,
            stored_password
        ):

            return jsonify(
                {
                    'error': 'Invalid password'
                }
            ), 401

        token = create_access_token(
            identity=email
        )

        return jsonify(
            {
                'access_token': token,
                'client_id': user.client_id,
                'message': 'Login Successful'
            }
        )

    except Exception as e:

        return jsonify(
            {
                'error': str(e)
            }
        ), 500