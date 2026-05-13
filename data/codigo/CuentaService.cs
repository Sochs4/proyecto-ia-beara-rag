namespace BancoDigital.Application
{
    public class CuentaService
    {
        public decimal ConsultarSaldo(CuentaBancaria cuenta)
        {
            return cuenta.Saldo;
        }
    }
}