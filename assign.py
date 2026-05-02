'''
We define a dynamic function called tests having the parameters 
test1 and test2
'''

def tests(test1, test2):
	# parameter test1 is equal to parameter test2 
	if test1 == test2:
		# If the parameters are equal then one can be returned one at a time.
		return test1
	else:
		# otherwise, return the other of the 2 test marks. Return makes the function to be used again. 
		return test2
#prompting to enter marks for test one and test two and change string to integer
test1 = int(input('Please enter Marks for test one: '))
test2 = int(input('Please enter Marks for test two: '))

'''
We define a dynamic function called course work having a parameter called coursework 
where we shall calculate the average and the final coursework marks.

'''
def courseWrk(cswork):
	#Variable testMarks to calculate coursework to the marks
	testsMark = tests(test1,test2)
	# Calculating the average of coursework 
	avgtestsCswork = (cswork + testsMark)/2
	#Appling 40%  to the average for final coursework marks
	fnltestsCswork = avgtestsCswork * (40/100)
	#printing a separator line for clarity and better organisation
	print('..............................')
	#Displaying the final coursework marks
	print('your final coursework marks is: ', fnltestsCswork)
	print('..............................')
#Prompting the user to enter their corsework marks and changing string to integer
cswork = int(input('Please enter your course work Marks: '))
#Calling the coursework function to display the final coursework marks.
courseWrk(cswork)