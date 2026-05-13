namespace BancoDigital.Domain
{
    public class Auditoria
    {
        public int AuditoriaId { get; set; }

        public int UsuarioId { get; set; }

        public string Operacion { get; set; }

        public DateTime Fecha { get; set; }

        public string DireccionIP { get; set; }
    }
}