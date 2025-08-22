from django.shortcuts import get_object_or_404, render
from django.http import JsonResponse
# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import System, Process

@api_view(['POST'])
def receive_system_data(request):
    data = request.data
    hostname = data.get('hostname')

    # Check if system with same hostname exists
    if System.objects.filter(hostname=hostname).exists():
        return Response({"name": ["System with this name already exists"]})

    # Create new system
    sys = System.objects.create(
        hostname=hostname,
        cpu_percent=data['cpu_percent'],
        total_memory=data['total_memory'],
        used_memory=data['used_memory'],
        memory_percent=data['memory_percent']
    )

    # Create processes
    process_objs = []
    for p in data['processes']:
        process_objs.append(Process(
            system=sys,
            pid=p['pid'],
            name=p['name'],
            ppid=p['ppid'],
            cpu_percent=p['cpu_percent'],
            memory_percent=p['memory_percent']
        ))

    Process.objects.bulk_create(process_objs)

    # Assign parents
    process_dict = {p.pid: p for p in Process.objects.filter(system=sys)}
    for p in process_dict.values():
        if p.ppid in process_dict:
            p.parent = process_dict[p.ppid]
            p.save()

    return Response({"name": "success", "system_id": sys.id})



def system_detail(request, system_id):
    try:
        system = System.objects.get(id=system_id)
    except System.DoesNotExist:
        return JsonResponse({'error': 'System not found'}, status=404)

    data = {
        'id': system.id,
        'hostname': system.hostname,
        'cpu_percent': system.cpu_percent,
        'used_memory': system.used_memory,
        'total_memory': system.total_memory,
        'memory_percent': system.memory_percent,
        'created_at': system.created_at.strftime('%Y-%m-%d %H:%M:%S'),
    }
    return JsonResponse(data)

def process_tree(request, system_id):
    try:
        system = System.objects.get(id=system_id)
    except System.DoesNotExist:
        return JsonResponse({'error': 'System not found'}, status=404)

    processes = system.processes.select_related('parent').all()
    
    # Build dictionary with id as key
    proc_dict = {}
    for p in processes:
        proc_dict[p.id] = {
            'id': p.id,
            'pid': p.pid,
            'ppid': p.ppid,
            'name': p.name,
            'cpu_percent': p.cpu_percent,
            'memory_percent': p.memory_percent,
            'children': []
        }

    # Build tree
    root_processes = []
    for p in processes:
        if p.parent_id:
            proc_dict[p.parent_id]['children'].append(proc_dict[p.id])
        else:
            root_processes.append(proc_dict[p.id])

    return JsonResponse({'hostname': system.hostname, 'processes': root_processes})


# monitor/views.py
from django.shortcuts import render


def dashboard(request):
    systems = System.objects.prefetch_related('processes').all()
    return render(request, "dashboard.html", {'systems': systems})
