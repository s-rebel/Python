'''Prority Queue'''
import queue
q=queue.PriorityQueue()
q.put('Sunny')
q.put('Bunny')
q.put('Chinny')
q.put('Minny')
q.put('Hunny')
while not q.empty():
	print(q.get(),end='	')