from step1_masks import calculate_gradient
from step2_convolution import process_images
from step3_magnitude import process_magnitude
from step4_direction import process_direction
from step5_nms import process_nms
from step6_hysteresis import process_hysteresis


#bsai23048
#noorulhuda
#assignment2
def main():
    sigma = 1
    T = 0.3

    # Step 1: Generate masks
    Gx, Gy, scale = calculate_gradient(sigma, T)
    print("1st step done")
    process_images("images", "output", Gx, Gy)
    print("2nd step done")
      # Step 3
    process_magnitude("images", "output", scale)
    print("3rd step done")
    #step 4 
    
    img_dir = "images"      # input images folder
    out_dir = "output"      # your existing output folder
    scale = 255             
    
    # Step 4
    process_direction(img_dir, out_dir)
    print("4th step done")
# Step 5
    process_nms(img_dir, out_dir)
    print("5th step (NMS) done")
    
    # Step 6
    process_hysteresis(out_dir, Th=100, Tl=50)
    print("6th step (Hysteresis) done")
    
if __name__ == "__main__":
    main()



