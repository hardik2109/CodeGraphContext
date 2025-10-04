// ssg.go
package main

import (
	"fmt"
	"io/ioutil"
	"os"
	"path/filepath"
	"strings"

	"github.com/russross/blackfriday/v2"
)

func main() {
	if len(os.Args) < 3 {
		fmt.Println("Usage: ssg input_dir output_dir")
		return
	}
	inDir := os.Args[1]
	outDir := os.Args[2]
	files, _ := ioutil.ReadDir(inDir)
	os.MkdirAll(outDir, 0755)
	for _, f := range files {
		if f.IsDir() || !strings.HasSuffix(f.Name(), ".md") {
			continue
		}
		md, _ := ioutil.ReadFile(filepath.Join(inDir, f.Name()))
		html := blackfriday.Run(md)
		outName := strings.TrimSuffix(f.Name(), ".md") + ".html"
		ioutil.WriteFile(filepath.Join(outDir, outName), html, 0644)
		fmt.Println("Generated", outName)
	}
}
