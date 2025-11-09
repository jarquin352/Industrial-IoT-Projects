import asyncio
import logging
import requests
import time
from asyncua import Server, ua
from asyncua.common.methods import uamethod

def get_exchange_rates():
    url = "https://api.frankfurter.dev/v1/latest?base=USD"
    r = requests.get(url)
    data = r.json()
    res = {
        'usd':data['amount'],
        'aud':data['rates']['AUD'],
        'bgn':data['rates']['BGN'],
        'eur':data['rates']['EUR'],
    }
    return res

async def main():
    _logger = logging.getLogger(__name__)
    server = Server()
    await server.init()
    server.set_endpoint("opc.tcp://localhost:4840/freeopcua/server/")

    uri = "https://frankfurter.dev/"
    idx = await server.register_namespace(uri)

    currency_obj = await server.nodes.objects.add_object(idx, "CurrencyEx")
    usdvar = await currency_obj.add_variable(idx, "USD", 1.0)
    audvar = await currency_obj.add_variable(idx, "AUD", 1.0)
    bgnvar = await currency_obj.add_variable(idx, "BGN", 1.0)
    eurvar = await currency_obj.add_variable(idx, "EUR", 1.0)

    await usdvar.set_writable()
    await audvar.set_writable()
    await eurvar.set_writable()
    await bgnvar.set_writable()

    async with server:
        while True:
            try:
                data = get_exchange_rates()
                await usdvar.write_value(data['usd'])
                await audvar.write_value(data['aud'])
                await eurvar.write_value(data['bgn'])
                await bgnvar.write_value(data['eur'])
                logging.info(f"Updates OPCUA values for: {data}")
                logging.info(f"Next update will not occur until: {60} seconds has lapsed.")

            except Exception as e:
                logging.error(f"Error updating values: {e}")

            await asyncio.sleep(10)

if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    asyncio.run(main(), debug=True)
