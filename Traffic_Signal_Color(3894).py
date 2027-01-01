class Solution(object):
    def trafficSignal(self, timer):
        signal = ''
        if timer == 0:
            signal = 'Green'
        elif timer == 30:
            signal = 'Orange'
        elif 30 < timer <= 90:
            signal = 'Red'
        else:
            signal = 'Invalid'
        return signal  
                  
        