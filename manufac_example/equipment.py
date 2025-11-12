class WaterTank:
    def __init__(self,location,capacity,cur_level):
        self.location = location
        self.capacity = capacity
        self.cur_level = cur_level

    def fill_tank(self,flow):
        available_space = self.capacity - self.cur_level
        water_added = min(flow, available_space)
        self.cur_level += water_added
        return water_added

    def drain_tank(self,flow):
        water_removed = min(flow,self.cur_level)
        self.cur_level -= water_removed
        return water_removed

    def current_tank_level(self):
        return self.cur_level

    def at_capacity(self):
        return self.cur_level >= self.capacity
    
    def __repr__(self):
        return f"WaterTank({self.location}), {self.cur_level/self.capacity}"


class WaterPump:
    def __init__(self, location, state=False, input_source=None, output_destination=None):
        self.location = location
        self.state = state
        self.input_source = input_source
        self.output_destination = output_destination

    def turn_on(self):
        self.state = True

    def turn_off(self):
        self.state = False

    def pump_water(self, flow_rate):
        if not self.state:
            print(f"Pump at {self.location} is OFF.")
            return 0

        if not self.input_source or not self.output_destination:
            return 0

        drained = self.input_source.drain_tank(flow_rate)
        if drained == 0:
            print("No water available in input source.")
            return 0

        added = self.output_destination.fill_tank(drained)
        if added < drained:
            leftover = drained - added
            self.input_source.fill_tank(leftover)
            print(f"Output tank full. {leftover} units returned to source.")

        print(f"Pump at {self.location} transferred {added} units of water.")
        return added

    def __repr__(self):
        state = "ON" if self.state else "OFF"
        return f"WaterPump({self.location}, {state})"

source_tank = WaterTank("Well", capacity=1000, cur_level=500)
storage_tank = WaterTank("Roof", capacity=800, cur_level=200)

pump1 = WaterPump("Ground Pump", state=True, input_source=source_tank, output_destination=storage_tank)

pump1.pump_water(300)

print(source_tank)
print(storage_tank)
