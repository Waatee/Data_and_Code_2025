clc
clear

ncFileBasePath='F:\SCI-2\Data\ET\GLEAM\NC\';
tiffOutFileBasePath='F:\SCI-2\Data\ET\GLEAM\TIF\';
imageList=dir(strcat(ncFileBasePath,'*.nc'));

for fileindex=1:length(imageList)
    filename=imageList(fileindex).name;
    year = filename(3:6);
    fileFullPath=strcat(ncFileBasePath,filename);
    ncinf = ncinfo(fileFullPath);
	% lat = 1800 double;
	% lon = 3600 double;
	% time = 12  int64;
	% E = 3600x1800x12 single fillvalue=-999;
    lat = ncread(fileFullPath,'lat');
    lon = ncread(fileFullPath,'lon');
    time = ncread(fileFullPath,'time');
    ET = ncread(fileFullPath,'E');
    
    SizeInfo=size(ET); % 12 month
    for subsetIndex=1:SizeInfo(3)
        data = ET(:,:,subsetIndex);
        clip_data = data(2851:2910,551:590);
        clip_data(clip_data==-999)=NaN;
        clip_data = rot90(clip_data); 
        tifOutputFullPath=strcat(tiffOutFileBasePath,year,num2str(subsetIndex,'%02d'),'.tif');
        R = georasterref('RasterSize', size(clip_data),'Latlim', [31.00 35.00], 'Lonlim', [105.00 111.00]);
        geotiffwrite(tifOutputFullPath,clip_data,R);
        disp(strcat(year,'-',num2str(subsetIndex),' is done!'))
    end   
end