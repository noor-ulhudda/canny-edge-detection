from step1_masks import calculate_gradient
from step2_convolution import process_images
from step3_magnitude import process_magnitude
from step4_direction import process_direction
from step5_nms import process_nms
from step6_hysteresis import process_hysteresis

# bsai23048
# noorulhuda
# assignment2

def main():
    T = 0.3
    img_dir = "images"
    out_dir = "Results"

    # Run for all required sigma values
    for sigma in [1, 0.5, 2]:
        #Step 1
        Gx, Gy, scale = calculate_gradient(sigma, T)
        print(f"Step 1 done for sigma={sigma}")

        #Step 2
        process_images(img_dir, out_dir, Gx, Gy, sigma)
        print(f"Step 2 done for sigma={sigma}")

        #Step 3
        process_magnitude(out_dir, sigma, scale)
        print(f"Step 3 done for sigma={sigma}")

        #Step 4
        process_direction(out_dir, sigma)
        print(f"Step 4 done for sigma={sigma}")

        #Step 5
        process_nms(out_dir, sigma)
        print(f"Step 5 done for sigma={sigma}")

        # Step 6: Hysteresis
    if sigma == 1:
        process_hysteresis(out_dir, sigma, Th=100, Tl=50, run_id="a")
        print("Step 6 done for sigma=1, Th=100, Tl=50")

        process_hysteresis(out_dir, sigma, Th=150, Tl=75, run_id="b")
        print("Step 6 done for sigma=1, Th=150, Tl=75")
    else:
        process_hysteresis(out_dir, sigma, Th=100, Tl=50)
        print(f"Step 6 done for sigma={sigma}")

if __name__ == "__main__":
    main()
