namespace BancoDigital.Domain
{
    public class CuentaBancaria
    {
        public int CuentaId { get; set; }

        public int ClienteId { get; set; }

        public string NumeroCuenta { get; set; }

        public decimal Saldo { get; set; }

        public bool Activa { get; set; }
    }
}