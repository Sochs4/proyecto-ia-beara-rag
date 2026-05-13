namespace BancoDigital.Application
{
    public class TransferenciaService
    {
        public bool RealizarTransferencia(
            CuentaBancaria origen,
            CuentaBancaria destino,
            decimal monto)
        {
            if (origen.Saldo < monto)
            {
                return false;
            }

            origen.Saldo -= monto;

            destino.Saldo += monto;

            return true;
        }
    }
}