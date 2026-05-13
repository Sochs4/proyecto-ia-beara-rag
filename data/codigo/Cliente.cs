namespace BancoDigital.Domain
{
    public class Cliente
    {
        public int ClienteId { get; set; }

        public string NombreCompleto { get; set; }

        public string DPI { get; set; }

        public string Correo { get; set; }

        public bool Activo { get; set; }
    }
}