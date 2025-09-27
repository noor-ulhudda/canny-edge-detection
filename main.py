from step1_masks import calculate_gradient

#bsai23048
#noorulhuda
#assignment2
def main():
    sigma = 1
    T = 0.3

    # Step 1: Generate masks
    Gx, Gy, scale = calculate_gradient(sigma, T)
    print("1st step done")

   

if __name__ == "__main__":
    main()
