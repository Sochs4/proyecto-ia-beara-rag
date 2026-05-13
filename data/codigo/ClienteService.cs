namespace BancoDigital.Application
{
    public class ClienteService
    {
        public Cliente ObtenerCliente(int clienteId)
        {
            return new Cliente
            {
                ClienteId = clienteId,
                NombreCompleto = "Juan Pérez"
            };
        }
    }
}