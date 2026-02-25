from http import HTTPStatus


def test_create_user(client):
    response = client.post(
        '/users/',
        json={
            'username': 'Teste',
            'password': 'Teste123',
            'email': 'teste@teste.com',
        },
    )

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        'username': 'Teste',
        'id': 1,
        'email': 'teste@teste.com',
    }


def test_read_users(client):
    response = client.get('/users/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'users': [
            {
                'username': 'Teste',
                'id': 1,
                'email': 'teste@teste.com',
            }
        ]
    }


def test_update_user(client):
    response = client.put(
        '/users/1',
        json={
            'password': '123',
            'username': 'TesteModificado',
            'id': 1,
            'email': 'teste@teste.com',
        },
    )

    assert response.json() == {
        'username': 'TesteModificado',
        'id': 1,
        'email': 'teste@teste.com',
    }


def teste_delete_user(client):
    response = client.delete('/users/1')

    assert response.json() == {'message': 'User Delete'}
