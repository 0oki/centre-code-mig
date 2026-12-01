#
#                               Makefile
#                              Mark NOBLE
#                       Mines ParisTech, France 
#
######################################################################
# Instructions: (in Makefile.config)
#	Make changes where necessary to reflect the needs of your
#	system, by commenting and uncommenting necessary lines
######################################################################
#                     Include options for your machine
include ./Makefile.config
#
######################################################################
# Instructions: Add in programs to be compiled
#
# Place to put Binaries
#BINDIR=~/Bin 
BINDIR=.
#
#

B1	= locprobaPS.exe

F1	= locprobaPS.o FTeik3d_2.0.o makevel_1.0.o 

ALL	= $(B1) clean install

all: $(ALL)

$(B1): $(F1)
	$(FC) $(FFLAGS) -o $@ $(F1)

install:
#	mv $(B1) $(BINDIR)

clean:
	/bin/rm -f *.o *genmod* *.mod *~
