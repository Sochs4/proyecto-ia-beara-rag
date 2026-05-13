namespace BancoDigital.Domain
{
    public class Movimiento
    {
        public int MovimientoId { get; set; }

        public int CuentaId { get; set; }

        public string TipoMovimiento { get; set; }

        public decimal Monto { get; set; }

        public DateTime Fecha { get; set; }
    }
}