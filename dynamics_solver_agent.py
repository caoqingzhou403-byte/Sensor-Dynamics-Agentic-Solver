"""
Agent Logic for Sensor Dynamics Simulation
Handles the mathematical extraction of time constants and differentiability checks.
"""

import re

class SensorDynamicsAgent:
    def __init__(self, llm_client):
        self.llm = llm_client
        self.system_prompt = """
        You are an Advanced Engineering Mathematics Expert. 
        Analyze the provided sensor signal flow diagram or differential equation.
        Calculate the system's time constant, check the differentiability of the input signal, 
        and output the optimal sampling rate for the microcontroller.
        """

    def analyze_sensor_equation(self, equation: str):
        # Construct the complex prompt requiring high token output
        prompt = f"""
        Given the sensor differential equation: {equation}
        1. Extract the transfer function.
        2. Identify the time constant (tau).
        3. Determine the system's step response.
        Please provide a detailed step-by-step mathematical proof.
        """
        
        print(f"Sending equation to LLM for deep reasoning: {equation}")
        response = self.llm.generate(prompt, system_prompt=self.system_prompt)
        
        # Parse the mathematical output
        time_constant = self._extract_tau(response)
        return time_constant

    def _extract_tau(self, response_text: str):
        # Regex to find calculated time constant in the LLM response
        match = re.search(r'tau\s*=\s*([\d\.]+)', response_text)
        return float(match.group(1)) if match else 0.01

if __name__ == "__main__":
    agent = SensorDynamicsAgent(llm_client="MIMO_API_PLACEHOLDER")
    # Example: First-order system equation
    eq = "0.05 * dy(t)/dt + y(t) = x(t)"
    tau = agent.analyze_sensor_equation(eq)
    print(f"Agent derived Time Constant: {tau} seconds")
