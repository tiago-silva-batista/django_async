import asyncio
import httpx
from django.http import HttpResponse

async def http_call_async():
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(f"{num}", flush=True)
    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org/get", timeout=10)
        print(f"[ds] HTTP {r.status_code}", flush=True)

# >>> DIAGNÓSTICO: aguarda terminar (garante prints)
async def ds_view(request):
    await http_call_async() 
    return HttpResponse("Contagem iniciada, veja o termial!")
