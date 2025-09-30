#!/usr/bin/env python
"""
Script de pruebas para la API de autenticación de MAES3
Ejecutar con: python test_api_auth.py
"""

import requests
import json
import sys
from datetime import datetime

# Configuración
API_BASE_URL = 'http://localhost:8000/auth/api'
TEST_USER_DATA = {
    'username': 'test_user_' + str(int(datetime.now().timestamp())),
    'email': f'test_{int(datetime.now().timestamp())}@example.com',
    'password': 'TestPassword123!',
    'password_confirm': 'TestPassword123!',
    'first_name': 'Usuario',
    'last_name': 'Prueba',
    'experience_level': 'beginner',
    'learning_areas': 'Python, Testing',
    'weekly_goal_hours': 10
}

class APITester:
    def __init__(self):
        self.session = requests.Session()
        self.access_token = None
        self.refresh_token = None
        self.test_user_id = None
        
    def log(self, message, success=True):
        status = "✅" if success else "❌"
        print(f"{status} {message}")
        
    def test_health_check(self):
        """Probar que la API esté funcionando"""
        try:
            response = self.session.get(f'{API_BASE_URL}/health/')
            if response.status_code == 200:
                data = response.json()
                self.log(f"Health Check: {data['message']}")
                return True
            else:
                self.log(f"Health Check falló: {response.status_code}", False)
                return False
        except Exception as e:
            self.log(f"Error en Health Check: {str(e)}", False)
            return False
    
    def test_register(self):
        """Probar registro de usuario"""
        try:
            response = self.session.post(
                f'{API_BASE_URL}/auth/register/',
                json=TEST_USER_DATA
            )
            
            if response.status_code == 201:
                data = response.json()
                self.access_token = data['tokens']['access']
                self.refresh_token = data['tokens']['refresh']
                self.test_user_id = data['user']['id']
                self.log(f"Registro exitoso: {data['message']}")
                return True
            else:
                error_data = response.json()
                self.log(f"Registro falló: {error_data}", False)
                return False
        except Exception as e:
            self.log(f"Error en registro: {str(e)}", False)
            return False
    
    def test_login(self):
        """Probar inicio de sesión"""
        try:
            login_data = {
                'username': TEST_USER_DATA['username'],
                'password': TEST_USER_DATA['password']
            }
            
            response = self.session.post(
                f'{API_BASE_URL}/auth/login/',
                json=login_data
            )
            
            if response.status_code == 200:
                data = response.json()
                self.access_token = data['access']
                self.refresh_token = data['refresh']
                self.log(f"Login exitoso: {data['message']}")
                return True
            else:
                error_data = response.json()
                self.log(f"Login falló: {error_data}", False)
                return False
        except Exception as e:
            self.log(f"Error en login: {str(e)}", False)
            return False
    
    def test_profile_get(self):
        """Probar obtener perfil"""
        try:
            headers = {'Authorization': f'Bearer {self.access_token}'}
            response = self.session.get(
                f'{API_BASE_URL}/profile/',
                headers=headers
            )
            
            if response.status_code == 200:
                data = response.json()
                self.log(f"Perfil obtenido: {data['user']['username']}")
                return True
            else:
                error_data = response.json()
                self.log(f"Obtener perfil falló: {error_data}", False)
                return False
        except Exception as e:
            self.log(f"Error al obtener perfil: {str(e)}", False)
            return False
    
    def test_profile_update(self):
        """Probar actualizar perfil"""
        try:
            headers = {'Authorization': f'Bearer {self.access_token}'}
            update_data = {
                'first_name': 'Usuario Actualizado',
                'weekly_goal_hours': 15,
                'experience_level': 'intermediate'
            }
            
            response = self.session.put(
                f'{API_BASE_URL}/profile/',
                json=update_data,
                headers=headers
            )
            
            if response.status_code == 200:
                data = response.json()
                self.log(f"Perfil actualizado: {data['message']}")
                return True
            else:
                error_data = response.json()
                self.log(f"Actualizar perfil falló: {error_data}", False)
                return False
        except Exception as e:
            self.log(f"Error al actualizar perfil: {str(e)}", False)
            return False
    
    def test_token_refresh(self):
        """Probar renovar token"""
        try:
            response = self.session.post(
                f'{API_BASE_URL}/auth/refresh/',
                json={'refresh': self.refresh_token}
            )
            
            if response.status_code == 200:
                data = response.json()
                self.access_token = data['access']
                if 'refresh' in data:
                    self.refresh_token = data['refresh']
                self.log("Token renovado exitosamente")
                return True
            else:
                error_data = response.json()
                self.log(f"Renovar token falló: {error_data}", False)
                return False
        except Exception as e:
            self.log(f"Error al renovar token: {str(e)}", False)
            return False
    
    def test_user_stats(self):
        """Probar obtener estadísticas de usuario"""
        try:
            headers = {'Authorization': f'Bearer {self.access_token}'}
            response = self.session.get(
                f'{API_BASE_URL}/stats/',
                headers=headers
            )
            
            if response.status_code == 200:
                data = response.json()
                stats = data['stats']
                self.log(f"Estadísticas obtenidas: Level {stats['level']}, {stats['points']} puntos")
                return True
            else:
                error_data = response.json()
                self.log(f"Obtener estadísticas falló: {error_data}", False)
                return False
        except Exception as e:
            self.log(f"Error al obtener estadísticas: {str(e)}", False)
            return False
    
    def test_password_reset_request(self):
        """Probar solicitud de recuperación de contraseña"""
        try:
            response = self.session.post(
                f'{API_BASE_URL}/auth/password-reset/',
                json={'email': TEST_USER_DATA['email']}
            )
            
            if response.status_code == 200:
                data = response.json()
                self.log(f"Solicitud de recuperación enviada: {data['message']}")
                
                # En modo DEBUG, mostrar información adicional
                if 'debug_info' in data:
                    debug = data['debug_info']
                    self.log(f"Debug - UID: {debug['uid']}, Token: {debug['token'][:20]}...")
                
                return True
            else:
                error_data = response.json()
                self.log(f"Solicitud de recuperación falló: {error_data}", False)
                return False
        except Exception as e:
            self.log(f"Error en solicitud de recuperación: {str(e)}", False)
            return False
    
    def test_change_password(self):
        """Probar cambio de contraseña"""
        try:
            headers = {'Authorization': f'Bearer {self.access_token}'}
            change_data = {
                'old_password': TEST_USER_DATA['password'],
                'new_password': 'NewTestPassword456!',
                'new_password_confirm': 'NewTestPassword456!'
            }
            
            response = self.session.post(
                f'{API_BASE_URL}/auth/change-password/',
                json=change_data,
                headers=headers
            )
            
            if response.status_code == 200:
                data = response.json()
                self.log(f"Contraseña cambiada: {data['message']}")
                # Actualizar la contraseña para futuras pruebas
                TEST_USER_DATA['password'] = change_data['new_password']
                return True
            else:
                error_data = response.json()
                self.log(f"Cambio de contraseña falló: {error_data}", False)
                return False
        except Exception as e:
            self.log(f"Error al cambiar contraseña: {str(e)}", False)
            return False
    
    def test_logout(self):
        """Probar cerrar sesión"""
        try:
            headers = {'Authorization': f'Bearer {self.access_token}'}
            response = self.session.post(
                f'{API_BASE_URL}/auth/logout/',
                json={'refresh': self.refresh_token},
                headers=headers
            )
            
            if response.status_code == 200:
                data = response.json()
                self.log(f"Logout exitoso: {data['message']}")
                return True
            else:
                error_data = response.json()
                self.log(f"Logout falló: {error_data}", False)
                return False
        except Exception as e:
            self.log(f"Error en logout: {str(e)}", False)
            return False
    
    def run_all_tests(self):
        """Ejecutar todas las pruebas"""
        print("🚀 Iniciando pruebas de la API de autenticación MAES3")
        print("=" * 60)
        
        tests = [
            ("Health Check", self.test_health_check),
            ("Registro de Usuario", self.test_register),
            ("Obtener Perfil", self.test_profile_get),
            ("Actualizar Perfil", self.test_profile_update),
            ("Renovar Token", self.test_token_refresh),
            ("Estadísticas de Usuario", self.test_user_stats),
            ("Solicitar Recuperación de Contraseña", self.test_password_reset_request),
            ("Cambiar Contraseña", self.test_change_password),
            ("Iniciar Sesión (con nueva contraseña)", self.test_login),
            ("Cerrar Sesión", self.test_logout),
        ]
        
        passed = 0
        total = len(tests)
        
        for test_name, test_func in tests:
            print(f"\n🧪 Ejecutando: {test_name}")
            try:
                if test_func():
                    passed += 1
                else:
                    print(f"   ⚠️  Prueba '{test_name}' falló")
            except Exception as e:
                print(f"   💥 Error inesperado en '{test_name}': {str(e)}")
        
        print("\n" + "=" * 60)
        print(f"📊 Resultados: {passed}/{total} pruebas exitosas")
        
        if passed == total:
            print("🎉 ¡Todas las pruebas pasaron! La API está funcionando correctamente.")
            return True
        else:
            print(f"⚠️  {total - passed} pruebas fallaron. Revisa la configuración.")
            return False

def main():
    """Función principal"""
    print("MAES3 - Pruebas de API de Autenticación")
    print("Asegúrate de que el servidor Django esté ejecutándose en http://localhost:8000")
    
    # Preguntar si continuar
    response = input("\n¿Continuar con las pruebas? (y/N): ").lower().strip()
    if response != 'y':
        print("Pruebas canceladas.")
        return
    
    tester = APITester()
    success = tester.run_all_tests()
    
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()