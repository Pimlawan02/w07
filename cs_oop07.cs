using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;

namespace HelloWorld
{
	public class Program
	{
		public static void Main(string[] args)
		{
		  Console.WriteLine("===== Circle ====");
			var cir1 = new Circle();
			cir1.CirInfo();
			var cir2 = new Circle(5.0);
			cir2.CirInfo();
			
			Console.WriteLine("\n===== Cylinder ====");
			var cy1 = new Cylinder();
			cy1.CyInfo();
			var cy2 = new Cylinder(6.0, 7.0);
			cy2.CyInfo();
			
			Console.WriteLine("\n===== Rectangle ====");
			var rec1 = new Rectangle();
			rec1.RecInfo();
			var rec2 = new Rectangle(7.0, 8.0);
			rec2.RecInfo();
		}
	}
}