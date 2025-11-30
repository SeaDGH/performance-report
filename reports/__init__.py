from .performance import PerformanceReport

class ReportFactory:
    _registry = {
        'performance': PerformanceReport,
    }

    def create(self, name: str):
        if name not in self._registry:
            raise KeyError(f"Unknown report: {name}")
        return self._registry[name]()
