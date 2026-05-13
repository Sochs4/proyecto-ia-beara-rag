namespace BancoDigital.Domain
{
    public class Transferencia
    {
        public int TransferenciaId { get; set; }

        public int CuentaOrigenId { get; set; }

        public int CuentaDestinoId { get; set; }

        public decimal Monto { get; set; }

        public DateTime Fecha { get; set; }

        public bool Exitosa { get; set; }
    }
}