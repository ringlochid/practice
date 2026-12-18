import clockIcon from '../images/icon-clock.svg'
import ethereumIcon from '../images/icon-ethereum.svg'
import avatarImage from '../images/image-avatar.png'
import equilibriumImage from '../images/image-equilibrium.jpg'

function App() {
  return (
    <div className="w-full min-h-svh bg-colors-blue-950 flex justify-center items-center font-outfit">
      <div className="w-80 p-6 bg-colors-blue-900 rounded-2xl shadow-[0px_25px_50px_0px_rgba(0,0,0,0.10)]">
        <div className="flex flex-col gap-6">
          <img className="w-full rounded-lg" src={equilibriumImage} alt="Equilibrium" />

          <div className="flex flex-col gap-4">
            <h1 className="text-colors-white text-xl font-semibold leading-7">Equilibrium #3429</h1>
            <p className="text-colors-blue-500 text-lg font-light leading-7">
              Our Equilibrium collection promotes balance and calm.
            </p>
          </div>

          <div className="flex justify-between items-center">
            <span className="flex items-center gap-2 text-colors-cyan-400 font-semibold">
              <img src={ethereumIcon} alt="" />
              0.041 ETH
            </span>
            <span className="flex items-center gap-2 text-colors-blue-500">
              <img src={clockIcon} alt="" />
              3 days left
            </span>
          </div>

          <hr className="border-colors-blue-800" />

          <div className="flex items-center gap-4">
            <img className="w-8 h-8 rounded-full border border-colors-white" src={avatarImage} alt="Jules Wyvern" />
            <p className="text-colors-blue-500">
              Creation of <span className="text-colors-white">Jules Wyvern</span>
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
