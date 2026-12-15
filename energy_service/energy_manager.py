
class EnergyManager:

    @staticmethod
    def calculate_bill(
        units_consumed: float,
        rate_per_unit: float,
        fixed_charge: float
    ) -> float:
        """Calculate an electricity bill based on consumption."""
        if units_consumed < 0 or rate_per_unit < 0 or fixed_charge < 0:
            raise ValueError("Values cannot be negative")

        total_bill = (units_consumed * rate_per_unit) + fixed_charge
        return round(total_bill, 2)

    @staticmethod
    def estimate_monthly_bill(
        units_consumed: float,
        days_elapsed: int,
        days_in_month: int,
        rate_per_unit: float,
        fixed_charge: float
    ) -> float:
        """Estimate the monthly bill using current consumption."""
        if units_consumed < 0 or rate_per_unit < 0:
            raise ValueError("Values cannot be negative")

        if days_elapsed <= 0 or days_in_month < days_elapsed:
            raise ValueError("Invalid number of days")

        daily_consumption = units_consumed / days_elapsed
        estimated_units = daily_consumption * days_in_month

        estimated_bill = (estimated_units * rate_per_unit) + fixed_charge
        return round(estimated_bill, 2)

    @staticmethod
    def compare_consumption(
        previous_units: float,
        current_units: float
    ) -> float:
        """Calculate percentage change in electricity consumption."""
        if previous_units < 0 or current_units < 0:
            raise ValueError("Consumption cannot be negative")

        if previous_units == 0:
            raise ValueError("Previous consumption must be greater than zero")

        percentage_change = (
            (current_units - previous_units) / previous_units
        ) * 100

        return round(percentage_change, 2)

    @staticmethod
    def get_energy_saving_tip(
        daily_consumption: float
    ) -> str:
        """Provide an energy-saving suggestion based on daily usage."""
        if daily_consumption < 0:
            raise ValueError("Consumption cannot be negative")

        if daily_consumption > 20:
            return "High daily usage. Consider optimizing AC usage and switching off unused appliances."

        elif daily_consumption > 10:
            return "Moderate daily usage. Consider using energy-efficient appliances."

        else:
            return "Your daily consumption is relatively low. Continue practicing energy-saving habits."
