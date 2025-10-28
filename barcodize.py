from subprocess import call
import pyqrcode
import sys
import cv2
import numpy as np

#usage: python barcodize.py myurl whatyouwanttocalltheimagefile maybewhatyouwantthecaptiontosay

def main():
    myurl = sys.argv[1]
    myfilename = sys.argv[2]
    #mycaption = "www.xn--yf2a.com"
    if len(sys.argv) >= 4:
        mycaption = sys.argv[3]
    else:
        mycaption = ""
    #print(sys.argv)
    #print(len(sys.argv))
    if len(sys.argv) >= 3:
        outfilename = sys.argv[2]
    if len(sys.argv) >= 4:
        mycaption = sys.argv[3]
    #print(outfilename)
    makeBarcode(myurl, myfilename, mycaption)
    if len(sys.argv) == 5:
        call("convert *.png out.pdf", shell=True)
    return

def makeBarcode(myurl, outfilename = "thisurl", mycaption = ""):
    qr = pyqrcode.create(myurl)
    #qr.svg("thisurl.svg", scale=4)
    #call("convert thisurl.svg thisurl.png", shell = True)
        #not working because of no rsvg-convert delegate. weird.
    qr.png("thisurl.png", scale=6)
        #needs pypng
    #baseimg = np.ones((200, 527, 3), np.uint8)*255
    baseimg = np.ones((250, 700, 3), np.uint8)*255
    qrimg = cv2.imread("thisurl.png")
    #qrimg = cv2.resize(qrimg, dsize = (200, 200), interpolation = cv2.INTER_LINEAR)
    qrimg = cv2.resize(qrimg, dsize = (250, 250), interpolation = cv2.INTER_LINEAR)
    qrimg = np.rot90(qrimg) #scans best when the three corner boxes look like an "L"
    #baseimg[0:200, 0:200] = qrimg
    #baseimg[0:200, -200:] = qrimg
    baseimg[0:250, 0:250] = qrimg
    baseimg[0:250, -250:] = qrimg
    #now do a caption in the middle for reference. About 120 wide x 150 tall space.
    fontScale = 2
    #fontFace = cv2.FONT_HERSHEY_SCRIPT_SIMPLEX #6
    fontFace = 1 #these are all dumb, but at least it works?
    baseimg = cv2.putText(baseimg, mycaption, (250, 40), fontFace, fontScale, (0,0,0))
    #and write the file.
    cv2.imwrite(outfilename, baseimg)
    call("convert -units PixelsPerInch -density 203 \""+outfilename+"\" \""+outfilename+"\"", shell = True)
    '''
    if mycaption == "":
        mycaption = stripHttp(myurl)
    '''
    #mycommand = "convert ( \"thisurl.svg\" -density 203 -resize 200x200 ) ( -gravity west -pointsize 5 -size 307x100 label:\"" + "/".join(myurl.split("/")[2:]) + "\" -density 203 -resize 307x200 -gravity east -extent 307x200! ) -gravity west +append -extent 527x200  \""+outfilename+".png\""
    '''
    mycommand = "convert ( \"thisurl.svg\" -density 203 -resize 200x200 ) ( -gravity west -pointsize 8 label:\"" + mycaption + "\" -density 203 -gravity west -extent 307x200! ) -gravity west +append -extent 527x200  \""+outfilename+".png\""
        #retarded. Just use cv2
    input("hi")
    call(mycommand, shell=True)
    '''
    call("rm \"thisurl.png\"", shell=True)
    #print(mycommand)
    return

def stripHttp(myurl):
    if (myurl[0:8] == "https://" or myurl[0:7] == "http://"):
        myurl = "/".join(myurl.split("/")[2:])
    return myurl

if __name__ == "__main__":
    main()
#
#