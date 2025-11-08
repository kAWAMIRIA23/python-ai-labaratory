// C Program to demonstrate the use of array 

#include <stdio.h> 

int main() 
{ 
	// array declaration and initialization 
	int arr[6] = { 10, 20, 30, 40, 50, 60 }; 

	// modifying element at index 2 
	arr[1] = 20; 

	// traversing array using for loop 
	printf("Elements in Array: "); 
	for (int i = 0; i < 5; i++) { 
		printf("%d ", arr[i]); 
	} 

	return 0; 
}

/*


#include <stdio.h>

int main () {
	char password;
	//int password;
printf("Enter your password\n");
scanf ("enter password %d" &enter your password );

if (password =='Maria')
{
	printf("password successful");

}
else
{
	printf("password incorrect");
}

	return 0;
}
*/