from django.db import models


class System(models.Model):
    hostname = models.CharField(max_length=255)
    cpu_percent = models.FloatField()
    total_memory = models.BigIntegerField()
    used_memory = models.BigIntegerField()
    memory_percent = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.hostname

class Process(models.Model):
    system = models.ForeignKey(System, related_name='processes', on_delete=models.CASCADE)
    pid = models.IntegerField()
    name = models.CharField(max_length=255)
    ppid = models.IntegerField(null=True, blank=True)
    cpu_percent = models.FloatField()
    memory_percent = models.FloatField()
    parent = models.ForeignKey('self', null=True, blank=True, related_name='children', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} (PID: {self.pid})"
