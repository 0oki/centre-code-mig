
subroutine makevel_1(velp,vels,p,nz,nx,ny,dz,dx,dy,nparam)
implicit none


integer				 ::i,nparam,nz,nx,ny
real,dimension(nparam)		 ::p
real,dimension(nz-1,nx-1,ny-1)	 ::velp,vels
real				 ::dx,dy,dz



velp(1:nint(p(3)/dz),1:nx-1,1:ny-1)=p(1)
vels(1:nint(p(3)/dz),1:nx-1,1:ny-1)=p(1)/p(2)

do i=6,nparam-3,3
	velp(nint(p(i-3)/dz)+1:nint(p(i)/dz),1:nx-1,1:ny-1)=p(i-2)
	vels(nint(p(i-3)/dz)+1:nint(p(i)/dz),1:nx-1,1:ny-1)=p(i-2)/p(i-1)
end do

velp(nint(p(nparam-3)/dz)+1:nz-1,1:nx-1,1:ny-1)=p(i-2)
vels(nint(p(nparam-3)/dz)+1:nz-1,1:nx-1,1:ny-1)=p(i-2)/p(i-1)

!return
end subroutine makevel_1
