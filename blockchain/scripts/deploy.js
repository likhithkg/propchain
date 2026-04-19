import hre from "hardhat";

async function main() {
  const { ethers } = hre;

  const PropChain = await ethers.getContractFactory("PropChainRegistry");

  const contract = await PropChain.deploy();
  await contract.waitForDeployment();

  console.log("🚀 Contract deployed at:", await contract.getAddress());
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});