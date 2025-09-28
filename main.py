from step1_masks import calculate_gradient
from step2_convolution import process_images
from step3_magnitude import process_magnitude

#bsai23048
#noorulhuda
#assignment2
def main():
    sigma = 1
    T = 0.3

    # Step 1: Generate masks
    Gx, Gy, scale = calculate_gradient(sigma, T)
    print("1st step done")
    #process_images("images", "output", Gx, Gy)
    #print("2nd step done")
      # Step 3
    process_magnitude("images", "output", scale)
    print("3rd step done")
if __name__ == "__main__":
    main()
