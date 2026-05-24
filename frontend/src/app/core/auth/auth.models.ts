export interface LoginRequest {
  username: string;
  password: string;
}

export interface AuthenticatedUser {
  id: string;
  keycloak_subject: string;
  username: string;
  name: string | null;
  email: string | null;
  roles: string[];
  permissions: string[];
}

export interface LoginResponse {
  user: AuthenticatedUser;
}

export interface MessageResponse {
  message: string;
}
