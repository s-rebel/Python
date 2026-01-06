'''Prority Queue'''
import queue
q=queue.PriorityQueue()
q.put((10,'Sunny'))
q.put((0,'Bunny'))
q.put((30,'Chinny'))
q.put((12,'Minny'))
q.put((20,'Hunny'))
while not q.empty():
	print(q.get()[1],end='	')