import re
import numpy as np

start_time = 8000;
end_time = 9300;
time_step=100;

N=(end_time-start_time)/time_step;
namewrite='bed_ch_ave.dat';

for t in range(int(N)):
    ti = t*time_step + start_time;
    nameread = 'bed_change_'+str(ti).zfill(5)+'.dat';
    fidread = open(nameread,'rt');
    flines = fidread.readlines();
    if t == 0:
        nn = re.findall('[0-9]+',flines[1]);
        nodes = int(nn[0]);
        elements = int(nn[1]);
        x = flines[2:nodes+2];
        x = np.array(x).astype(float); # Converting str list to float array
        y = flines[nodes+2:2*nodes+2];
        y = np.array(flines[nodes+2:2*nodes+2]).astype(float); # Converting str list to float array
        z = x*0;
        zbar = z;
        skip = 2+nodes*3+elements*4;
        tau = flines[skip:skip+elements];
        tau = np.array(tau).astype(float);
        tau_bar = tau;
        skip = skip + elements*9;
        rigidity = flines[skip:skip+elements];
        rigidity = np.array(rigidity).astype(float);
        skip = skip + elements;
        nv  = flines[skip:skip+elements];
        nv1 = [];
        nv2 = [];
        nv3 = [];
        for ii in nv:
            nv1.append(ii.split( )[0]);
            nv2.append(ii.split( )[1]);
            nv3.append(ii.split( )[2]);

        nv1 = np.array(nv1).astype(int);
        nv2 = np.array(nv2).astype(int);
        nv3 = np.array(nv3).astype(int);

    z = flines[2*nodes+2:3*nodes+2];
    z = np.array(z).astype(float); # Converting str list to float array
    zbar = (zbar*t+z)/(t+1);
    skip = 2+nodes*3+elements*4;
    tau = flines[skip:skip+elements];
    tau = np.array(tau).astype(float);
    tau_bar = (tau_bar*t+tau)/(t+1);
    fidread.close();
    print('**** File '+nameread+' is read and closed ****');


zrms = 0.*z;
tau_rms = 0.*tau;
for t in range(int(N)):
    ti = t*time_step + start_time;
    nameread = 'bed_change_'+str(ti).zfill(5)+'.dat';
    fidread = open(nameread,'rt');
    flines = fidread.readlines();
    z = flines[2*nodes+2:3*nodes+2];
    z = np.array(z).astype(float); # Converting str list to float array
    zrms = zrms + np.power((z-zbar),2);
    skip = 2+nodes*3+elements*4;
    tau = flines[skip:skip+elements];
    tau = np.array(tau).astype(float);
    tau_rms = tau_rms + np.power((tau-tau_bar),2);
    fidread.close()
    print('**** File '+nameread+' is read for zrms and closed ****');


zrms = np.sqrt(zrms/N);        
tau_rms = np.sqrt(tau_rms/N);        
file_out = open(namewrite,'w')
file_out.write('TITLE     = \"Averaged Data for Amu ALI\" \n');
file_out.write('VARIABLES = \"X\" \"Y\" \"Zbar\" \"Zrms\" \"tau_bar\" \"tau_rms\" \"Rigidity\" \n');
file_out.write('ZONE T=\"TRIANGLES\" \n');
file_out.write('N='+str(nodes)+', E='+str(elements)+' \n');
file_out.write('F=FEBLOCK, ET=TRIANGLE, VARLOCATION=([1-6]=NODAL,[7]=CELLCENTERED) \n');

for xx in x:
    file_out.write('{:1.8e} \n'.format(xx));
for xx in y:
    file_out.write('{:1.8e} \n'.format(xx));
for xx in zbar:
    file_out.write('{:1.8e} \n'.format(xx));
for xx in zrms:
    file_out.write('{:1.8e} \n'.format(xx));
for xx in tau_bar:
    file_out.write('{:1.8e} \n'.format(xx));
for xx in tau_rms:
    file_out.write('{:1.8e} \n'.format(xx));
for xx in rigidity:
    file_out.write('{:1.8e} \n'.format(xx));
for a, b, c in zip(nv1, nv2, nv3):
    file_out.write('{} {} {} \n'.format(a,b,c));
file_out.close();

print('\n  finished writing in tecplot format, mokhlesim Amu ALI \n');
