program loc1

implicit none

! Global variables
! ----------------
! event located
real :: locxn,locyn,loczn,resn,dz,dx,dy
integer :: nstat,nz,nx,ny,nsweep,nev,nparam
real,allocatable,dimension(:)::xrcv,zrcv,yrcv
integer ::i,j,k,l,ierr
real    :: sigmapi,sigmasi,sumtobs,t0n
real,allocatable,dimension(:,:,:)::tt,velp,vels
real,allocatable,dimension(:,:,:)::res,tcaltild
real,allocatable,dimension(:,:)  ::tobsp,tobss,tobsptild,tobsstild
real,allocatable,dimension(:)  ::q,sigmap,sigmas
character(132)      ::filename_picks,filename_rcv,filename_loc,filename_locbin,filename_vel,filename_velS
real,allocatable,dimension(:,:,:)::sumtcal,ressum,resi,t0j

filename_rcv   = 'pos-stations/position_stations.txt'
filename_picks = 'temps-reception/temps_pointe.txt'
filename_vel = 'modeles-vitesse/rmodified_mdv_rth2.txt'
filename_locbin = 'pb-inverse/espace_proba_binaire'
filename_loc = 'pb-inverse/resultat_loc' 

   read(*,*)
   read(*,*)nz,nx,ny   
   read(*,*)
   read(*,*)dz,dx,dy   
   read(*,*)
   read(*,*)nsweep
   read(*,*)
   read(*,*)nstat
   read(*,*)
   read(*,*)sigmapi
   read(*,*)
   read(*,*)sigmasi
   read(*,*)
   read(*,*)nev
   read(*,*)
   read(*,*)nparam



allocate(xrcv(nstat),stat=ierr)
allocate(yrcv(nstat),stat=ierr)
allocate(zrcv(nstat),stat=ierr)
allocate(tobsp(nstat,nev),stat=ierr)
allocate(tobss(nstat,nev),stat=ierr)
allocate(tobsptild(nstat,nev),stat=ierr)
allocate(tobsstild(nstat,nev),stat=ierr)
allocate(velp(nz-1,nx-1,ny-1),stat=ierr)
allocate(vels(nz-1,nx-1,ny-1),stat=ierr)
allocate(tt(nz,nx,ny),stat=ierr)
allocate(ressum(nz,nx,ny),stat=ierr)
allocate(sumtcal(nz,nx,ny),stat=ierr)
allocate(res(nz,nx,ny),stat=ierr)
allocate(resi(nz,nx,ny),stat=ierr)
allocate(t0j(nz,nx,ny),stat=ierr)
allocate(tcaltild(nz,nx,ny),stat=ierr)
allocate(q(nparam),stat=ierr)
allocate(sigmap(nev),stat=ierr)
allocate(sigmas(nev),stat=ierr)

!N stations
open(20,file=filename_rcv,form='formatted',status='old')
do i=1,nstat
read (20,*) zrcv(i),xrcv(i),yrcv(i)
end do
close(20)

open(50,file=filename_loc,form='formatted',status='unknown')


if (nparam==0) then
open(130,file=filename_vel,form='unformatted',status='unknown',access='direct', &
     recl=4*(nx-1)*(ny-1)*(nz-1))
read(130,rec=1)velp
close(130)
open(130,file=filename_velS,form='unformatted',status='unknown',access='direct', &
     recl=4*(nx-1)*(ny-1)*(nz-1))
read(130,rec=1)vels
close(130)
else
open(40,file=filename_vel,form='formatted',status='unknown')
read (40,*) q(:)
call makevel_1(velp,vels,q(:),nz,nx,ny,dz,dx,dy,nparam) 
close(40)
end if


open(30,file=filename_picks,form='formatted',status='unknown')
do j=1,nev
do i=1,nstat
read (30,*) tobsp(i,j),tobss(i,j)
end do
end do
close(30)


sigmap=0.
sigmas=0.


do j=1,nev
sumtobs=0.
  do i=1,nstat
   if (tobsp(i,j) .gt. 0.) then
  sumtobs=sumtobs+(1/sigmapi**2)*tobsp(i,j)
  sigmap(j)=sigmap(j)+1/sigmapi**2
  end if
  end do
  do i=1,nstat
   if (tobss(i,j) .gt. 0.) then
  sumtobs=sumtobs+(1/sigmasi**2)*tobss(i,j)
  sigmas(j)=sigmas(j)+1/sigmasi**2
  end if
  end do
  do i=1,nstat
  if (tobsp(i,j) .gt. 0.) then
  tobsptild(i,j)=tobsp(i,j)-sumtobs/(sigmap(j)+sigmas(j))
  else
  tobsptild(i,j)=-0.005
  end if
  end do
  do i=1,nstat
  if (tobss(i,j) .gt. 0.) then
  tobsstild(i,j)=tobss(i,j)-sumtobs/(sigmap(j)+sigmas(j))
  else
  tobsstild(i,j)=-0.005
  end if
  end do
end do


do j=1,nev
res=0.
ressum=0.
sumtcal=0.
t0j=0.
tcaltild=0.
  do i=1,nstat
  if (tobsp(i,j) .gt. 0.) then
  call FTeik3d_2(velp,tt,nz,nx,ny,zrcv(i),xrcv(i),yrcv(i),dz,dx,dy,nsweep,5.)
  sumtcal=sumtcal+(1/sigmapi**2)*tt
  t0j=t0j+(1/sigmapi**2)*(tobsp(i,j)-tt)
  end if
  end do

  do i=1,nstat
  if (tobss(i,j) .gt. 0.) then
  call FTeik3d_2(vels,tt,nz,nx,ny,zrcv(i),xrcv(i),yrcv(i),dz,dx,dy,nsweep,5.)
  sumtcal=sumtcal+(1/sigmasi**2)*tt
  t0j=t0j+(1/sigmasi**2)*(tobss(i,j)-tt)
  end if
  end do

  do i=1,nstat
  if (tobsp(i,j) .gt. 0.) then
  call FTeik3d_2(velp,tt,nz,nx,ny,zrcv(i),xrcv(i),yrcv(i),dz,dx,dy,nsweep,5.)
  tcaltild=tt-sumtcal/(sigmap(j)+sigmas(j))
  resi=(1/sigmapi**2.)*(tobsptild(i,j) - tcaltild)**2.
  ressum=ressum+resi
!	write(*,*) i,resi(47,160,115),ressum(47,160,115)
  tcaltild=0.
  end if
  end do
 
  do i=1,nstat
  if (tobss(i,j) .gt. 0.) then
  call FTeik3d_2(vels,tt,nz,nx,ny,zrcv(i),xrcv(i),yrcv(i),dz,dx,dy,nsweep,5.) 
  tcaltild=tt-sumtcal/(sigmap(j)+sigmas(j))
  resi=(1/sigmasi**2.)*(tobsstild(i,j) - tcaltild)**2.
  ressum=ressum+resi
!  write(*,*) i,resi(47,160,115),ressum(47,160,115)
  tcaltild=0.
  end if
  end do

!write(*,*) "ressum",ressum(47,160,115)

res=(sigmap(j)+sigmas(j))*1.*exp(-0.5*ressum)
resn=0.
  do k=1,ny
  do l=1,nx
  do i=1,nz
      if(res(i,l,k) .gt. resn) then
      resn = res(i,l,k)
      locyn = k-1
      locxn = l-1
      loczn = i-1
      t0n=t0j(i,l,k)/(sigmap(j)+sigmas(j))
      end if
  end do
  end do
  end do

write(*,*) locxn*dx,locyn*dy,loczn*dz-500.,t0n,resn
write(50,*) locxn*dx,locyn*dy,loczn*dz-500.,t0n,resn


if (j==1) then
open(140,file=filename_locbin,form='unformatted',status='unknown',access='direct', &
     recl=4*nx*ny*nz)
write(140,rec=1)res
close(140)
end if

end do

close(50)

end program loc1
