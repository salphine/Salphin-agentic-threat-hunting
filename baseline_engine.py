import statistics
from typing import Dict, List, Tuple

class BehavioralBaseline:
    """
    Tracks four behavioral signals per agent:
    1. Token velocity (tokens per call)
    2. Tool call rate (calls per minute)
    3. Tool sequence entropy (diversity of tools used)
    4. Argument length (character count)
    """
    def __init__(self, window_size: int = 14):
        self.window_size = window_size
        self.token_history: Dict[str, List[int]] = {}
        self.tool_sequence: Dict[str, List[str]] = {}
        self.arg_length_history: Dict[str, List[int]] = {}
        self.call_timestamps: Dict[str, List[float]] = {}

    def record(self, agent_id: str, token_count: int, tool_name: str, arg_length: int, timestamp: float):
        if agent_id not in self.token_history:
            self.token_history[agent_id] = []
            self.tool_sequence[agent_id] = []
            self.arg_length_history[agent_id] = []
            self.call_timestamps[agent_id] = []
        
        self.token_history[agent_id].append(token_count)
        self.tool_sequence[agent_id].append(tool_name)
        self.arg_length_history[agent_id].append(arg_length)
        self.call_timestamps[agent_id].append(timestamp)
        
        # Keep window
        for hist in [self.token_history, self.tool_sequence, self.arg_length_history, self.call_timestamps]:
            if len(hist[agent_id]) > self.window_size:
                hist[agent_id].pop(0)

    def _z_score_anomaly(self, history: List[int], current: int, sigma: float = 3.0) -> Tuple[bool, float, float, float]:
        if len(history) < 3:
            return False, 0.0, 0.0, 0.0
        mean = statistics.mean(history)
        std = statistics.stdev(history) if len(history) > 1 else 0.0
        if std == 0:
            return False, 0.0, mean, std
        z = (current - mean) / std
        return abs(z) > sigma, z, mean, std

    def analyze(self, agent_id: str, token_count: int, tool_name: str, arg_length: int) -> Dict:
        result = {
            "agent_id": agent_id,
            "anomaly_detected": False,
            "signals": {}
        }
        
        # Signal 1: Token Velocity
        if agent_id in self.token_history:
            anom, z, mean, std = self._z_score_anomaly(self.token_history[agent_id], token_count)
            result["signals"]["token_velocity"] = {"anomaly": anom, "z_score": round(z, 2), "mean": round(mean, 2), "std": round(std, 2)}
            if anom:
                result["anomaly_detected"] = True
        
        # Signal 2: Argument Length
        if agent_id in self.arg_length_history:
            anom, z, mean, std = self._z_score_anomaly(self.arg_length_history[agent_id], arg_length)
            result["signals"]["argument_length"] = {"anomaly": anom, "z_score": round(z, 2), "mean": round(mean, 2), "std": round(std, 2)}
            if anom:
                result["anomaly_detected"] = True
        
        # Signal 3: Tool Sequence Entropy (tool switching frequency)
        if agent_id in self.tool_sequence:
            tools = self.tool_sequence[agent_id]
            unique_tools = len(set(tools))
            entropy = unique_tools / len(tools) if tools else 0
            result["signals"]["tool_diversity"] = {"unique_tools": unique_tools, "entropy": round(entropy, 2)}
            if entropy > 0.8 and len(tools) >= 5:
                result["anomaly_detected"] = True
        
        # Signal 4: Call Rate (calls in last 60 seconds)
        if agent_id in self.call_timestamps:
            recent = [t for t in self.call_timestamps[agent_id] if t > (self.call_timestamps[agent_id][-1] - 60)]
            result["signals"]["call_rate_per_min"] = {"count": len(recent)}
            if len(recent) > 10:
                result["anomaly_detected"] = True
        
        return result