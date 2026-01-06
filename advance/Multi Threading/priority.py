'''Prority Queue'''
import queue
q=queue.PriorityQueue()
q.put(10)
q.put(0)
q.put(30)
q.put(12)
q.put(20)
while not q.empty():
	print(q.get(),end='	')