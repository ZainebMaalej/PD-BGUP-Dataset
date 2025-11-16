from glob import glob
import os
import cv2

# define the paths to your input images and to where you want to put the output images    
in_dir = 'Segmented Images'
out_dir = 'Segmented Images/Output'

# read the input image file names with paths into a list
infiles = in_dir + '/*.png'
img_names = glob(infiles)
print(img_names)

  
# loop over each input image in a for loop
for fn in img_names:
    print('processing %s...' % fn)

    # read an input image as gray
    im_gray = cv2.imread(fn, 0)
    im_gray = cv2.imread(fn, 1)

    
    thresh = cv2.Canny(img, 50, 10)
    thresh = cv2.dilate(thresh, None, iterations=1)
    thresh = cv2.erode(thresh, None, iterations=1)

    # write the result to disk in the previously created output directory
    name = os.path.basename(fn)
    outfile = out_dir + '/' + name
    cv2.imwrite(outfile, thresh)
    #pathtosave = 'output/*.png'
    #cv2.imwrite(pathtosave, im_bw)
    
    ##Finding the contours in the thresholded image and storing them in an array.
    contours, _ = cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_TC89_L1)

    #Finding the area of all the contours and storing them in an array.
    area = []
    for c in contours:
        ar = cv2.contourArea(c)
        area.append(ar)

    #Sorting the contours according to the area (descending order).
    sorteddata = sorted(zip(area, contours), key=lambda x: x[0], reverse=True)
    
    # Function to show array of images (intermediate results)
    def show_images(images):
        for i, img in enumerate(images):
            cv2.imshow("image_" + str(i), img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

    orig = rslt.copy()
# 3-Calculate how many pixels are there per metric
# Reference object dimensions
# Here for reference I have used a 2cm x 2cm square
    ref_object = contours[0]
    box = cv2.minAreaRect(ref_object) # the bounding rectangle is drawn with a minimum area
    box = cv2.boxPoints(box) # to find the 4 points defining the rotated rectangle provided to it 
    box = np.array(box, dtype="int")
    box = perspective.order_points(box) #order the pnts in the contour such that they appear in top-left,top-right,bottom-right,bottom-left order
    (tl, tr, br, bl) = box 
    dist_in_pixel = euclidean(tl, tr)
    dist_in_cm = 2
    pixel_per_cm = dist_in_pixel/dist_in_cm



# 4-Compute results height and width
# Draw remaining contours
    for cnt in contours:
        box = cv2.minAreaRect(cnt)
        box = cv2.boxPoints(box)
        box = np.array(box, dtype="int")
        box = perspective.order_points(box)
        (tl, tr, br, bl) = box
        cv2.drawContours(orig, [box.astype("int")], -1, (0, 0, 255), 2)
        mid_pt_horizontal = (tl[0] + int(abs(tr[0] - tl[0])/2), tl[1] + int(abs(tr[1] - tl[1])/2))
        mid_pt_verticle = (tr[0] + int(abs(tr[0] - br[0])/2), tr[1] + int(abs(tr[1] - br[1])/2))
        wid = euclidean(tl, tr)/pixel_per_cm
        ht = euclidean(tr, br)/pixel_per_cm
        cv2.putText(orig, "{:.1f}cm".format(wid), (int(mid_pt_horizontal[0] - 15), int(mid_pt_horizontal[1] - 10)), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)
        cv2.putText(orig, "{:.1f}cm".format(ht), (int(mid_pt_verticle[0] - 10), int(mid_pt_verticle[1]) + 10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)

        name = os.path.basename(fn)
        outfile = out_dir + '/' + name
        cv2.imwrite(outfile, orig)