namespace BancoDigital.Domain
{
    public class Usuario
    {
        public int UsuarioId { get; set; }

        public string Username { get; set; }

        public string PasswordHash { get; set; }

        public string Rol { get; set; }
    }
}